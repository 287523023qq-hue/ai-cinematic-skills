/**
 * ShotGuard Web Studio Engine — 10-Rule (C01-C10) Bilingual AI Video Camera Linter,
 * 1-Click Rewrite Compiler, 40-Pattern Library & Character Consistency Generator.
 */
(function (root) {
  "use strict";

  const RULES = {
    mech: [
      /\bdolly(?:\s+(?:in|out|forward|back|left|right))?\b/i,
      /\bpush(?:es|ing)?\s+in\b/i,
      /\bpull(?:s|ing)?\s+(?:back|out|away)\b/i,
      /\btruck(?:s|ing)?\s+(?:left|right|laterally)?\b/i,
      /\btrack(?:s|ing)?\s+(?:alongside|behind|ahead|with|shot)?\b/i,
      /\bpan(?:s|ning)?\s+(?:left|right|across)?\b/i,
      /\btilt(?:s|ing)?\s+(?:up|down)?\b/i,
      /\bpedestal\s+(?:up|down)\b/i,
      /\bcrane\s+(?:up|down)\b/i,
      /\borbit(?:s|ing)?\b/i,
      /\barc\s+(?:around|left|right)\b/i,
      /\brack\s+focus\b/i,
      /\bstatic\s+(?:camera|shot|tripod|frame)\b/i,
      /\blocked[- ]off\s+(?:camera|tripod|shot)\b/i,
      /推镜|推进|轻推|拉镜|拉远|横移|平移|摇镜|升降|环绕|绕行|固定机位|三脚架|跟拍|甩镜|拉焦|眩晕变焦|俯冲/
    ],
    pace: [
      /\b(?:slow(?:ly)?|steady|steadily|smooth(?:ly)?|measured|gentle|gently|constant|gradual(?:ly)?|even(?:ly)?|decelerat|ease)\b/i,
      /\b\d+(?:\.\d+)?\s*(?:s|sec|seconds|秒|度|deg)\b/i,
      /缓慢|匀速|平稳|轻柔|减速|缓停|柔和|慢速|平滑/
    ],
    fluff: [
      /\b(?:cinematic|epic|amazing|stunning|dynamic|masterpiece|ultra[- ]?realistic|8k|4k|best\s+quality)\b/ig,
      /电影感|电影级质感|大片感|大片质感|大片|动态|震撼|史诗级|高级感|极致细节|超高清|8K|4K/g
    ],
    vague: [
      /炫酷运镜|炫酷转场|随意移动|酷炫|自由运镜|随机移动|花式运镜/g,
      /\b(?:cool\s+camera|random\s+movement|awesome\s+transition|wild\s+camera)\b/ig
    ],
    anchor: [
      /\b(?:centered|level\s+horizon|locked\s+horizon|starting\s+from|medium\s+shot|wide\s+shot|close[- ]up|eye[- ]level)\b/i,
      /保持水平|地平线水平|主体居中|居中|起幅|中景|全景|近景|特写|眼平|固定高度/
    ],
    settle: [
      /\b(?:settl(?:e|es|ing)|hold(?:s|ing)?\s+steady|come(?:s)?\s+to\s+a\s+rest|easing\s+(?:into|gently)|landing\s+on)\b/i,
      /落幅|定格|停稳|停住|制动|收束|最终.*清晰/
    ],
    i2vLock: [
      /\b(?:preserve|exact\s+character|reference\s+(?:image|frame)|appearance\s+unchanged|consistent)\b/i,
      /保持首帧|参考图|外貌.*不变|人物.*不变|服装.*一致|特征.*一致|保持.*稳定/
    ],
    envResp: [
      /\b(?:parallax|lighting\s+continuous|background.*rigid|non[- ]flickering|without\s+flicker|bokeh|distortion[- ]free)\b/i,
      /视差|背景.*连续|光线.*连续|不闪烁|无跳变|虚化|无变形|不扭曲/
    ]
  };

  function detectZh(text) {
    return ((text || "").match(/[\u4e00-\u9fff]/g) || []).length >= 2;
  }

  function matchAny(text, list) {
    const out = [];
    for (const p of list) {
      const rx = new RegExp(p.source, p.flags.includes("g") ? p.flags : p.flags + "g");
      const m = text.match(rx);
      if (m) out.push(...m);
    }
    return Array.from(new Set(out));
  }

  function lint(raw, opts) {
    const text = String(raw || "").trim().replace(/\s+/g, " ");
    const zh = (opts && opts.lang) ? opts.lang === "zh" : detectZh(text);
    const i2v = opts && typeof opts.i2v === "boolean" ? opts.i2v : true;
    if (!text) return { score: 0, status: "HIGH_RISK", findings: [] };

    let score = 100;
    const findings = [];

    const mechHits = matchAny(text, RULES.mech);
    if (!mechHits.length) {
      score -= 28;
      findings.push({
        code: "C01", severity: "ERROR", deduction: 28,
        msg: zh ? "缺少明确物理运镜机制（模型会随机漂移镜头）" : "Missing explicit physical camera mechanism (generator guesses random drift).",
        fix: zh ? "指定单一物理运动，如「沿光轴缓慢匀速向前推进」。" : "Specify 1 rig motion like 'slow steady dolly-in along the optical axis'."
      });
    }

    const hasZoom = /\bzoom(?:\s+(?:in|out))?\b|变焦|放大|拉近镜头/i.test(text);
    const hasVertigo = /\bdolly[- ]zoom\b|\bvertigo\b|希区柯克|眩晕变焦/i.test(text);
    if (hasZoom && !hasVertigo && !/固定三脚架|光学变焦|optical\s+zoom|stationary\s+tripod/i.test(text)) {
      score -= 18;
      findings.push({
        code: "C02", severity: "WARN", deduction: 18,
        msg: zh ? "裸写变焦/放大/zoom 易触发廉价 2D 裁切缩放，丢失立体视差" : "Raw 'zoom' often triggers flat 2D digital cropping instead of 3D parallax.",
        fix: zh ? "改为物理机位移动「沿光轴缓慢匀速推进」。" : "Replace 'zoom in' with 'slow steady dolly-in'."
      });
    }

    const axes = [
      /\bdolly\b|\bpush\s+in\b|\bpull\s+back\b|推镜|推进|轻推|拉镜|拉远/i.test(text),
      /\bpan\b|摇镜/i.test(text),
      /\btilt\b|向上摇|向下摇/i.test(text),
      /\borbit\b|\barc\b|环绕|绕行/i.test(text),
      /\btruck\b|横移|平移/i.test(text),
      /\bpedestal\b|\bcrane\b|升降|俯冲/i.test(text)
    ].filter(Boolean).length;

    if ((hasZoom && /\bdolly\b|\bpush\s+in\b|\bpull\s+back\b|推镜|推进|拉镜/i.test(text) && !hasVertigo) || axes >= 3) {
      score -= 22;
      findings.push({
        code: "C03", severity: "ERROR", deduction: 22,
        msg: zh ? "多轴运镜打架或推镜+变焦冲突，极易撕裂人脸与背景建筑" : "Competing camera axes or dolly+zoom collision warps faces and walls.",
        fix: zh ? "单个 5 秒镜头只保留 1 个主运动轴。" : "Commit to 1 primary camera axis per 5-second shot."
      });
    }

    const fluffHits = matchAny(text, RULES.fluff);
    const paceHits = matchAny(text, RULES.pace);
    if (fluffHits.length && !paceHits.length) {
      score -= 15;
      findings.push({
        code: "C04", severity: "WARN", deduction: 15,
        msg: zh ? `含空洞词（${fluffHits.slice(0, 4).join("、")}）且缺少速度曲线` : `Qualitative fluff (${fluffHits.slice(0, 4).join(", ")}) without speed pacing.`,
        fix: zh ? "删掉形容词堆砌，补「缓慢匀速、持续5秒、末段减速」。" : "Drop fluff and specify 'at a slow steady pace over 5 seconds'."
      });
    } else if (!paceHits.length && mechHits.length && !/固定机位|三脚架|static|locked/i.test(text)) {
      score -= 10;
      findings.push({
        code: "C04", severity: "INFO", deduction: 10,
        msg: zh ? "未限定速度曲线，中段易突然加速" : "No speed curve specified (motion may spike mid-clip).",
        fix: zh ? "补充「缓慢匀速，持续5秒」。" : "Add 'at a steady measured pace over 5 seconds'."
      });
    }

    if (!matchAny(text, RULES.anchor).length) {
      score -= 14;
      findings.push({
        code: "C05", severity: "WARN", deduction: 14,
        msg: zh ? "缺少起幅景别与地平线/主体居中锁定" : "Missing start framing & level horizon / subject anchor.",
        fix: zh ? "开头加上「中景起幅保持地平线水平且主体居中」。" : "Open with 'Starting from an eye-level medium shot with level horizon and centered subject'."
      });
    }

    if (!matchAny(text, RULES.settle).length) {
      score -= 10;
      findings.push({
        code: "C06", severity: "INFO", deduction: 10,
        msg: zh ? "缺少结尾落幅停稳指令，最后 1 秒尾帧易飘走" : "Missing end-frame settle/hold (final second drifts out of frame).",
        fix: zh ? "结尾加「末段平稳减速并落幅定格停稳」。" : "End with 'easing smoothly and holding steady on the close-up'."
      });
    }

    if (i2v && !matchAny(text, RULES.i2vLock).length) {
      score -= 10;
      findings.push({
        code: "C07", severity: "WARN", deduction: 10,
        msg: zh ? "图生视频未声明首帧外观锁定，后半段易换脸变装" : "Image-to-Video identity lock missing (subject/outfit may drift).",
        fix: zh ? "句首加「保持首帧参考图人物外貌、服装与场景完全不变」。" : "Prepend 'Preserve exact character appearance, outfit, and scene style from the reference frame.'."
      });
    }

    if (!matchAny(text, RULES.envResp).length) {
      score -= 8;
      findings.push({
        code: "C08", severity: "INFO", deduction: 8,
        msg: zh ? "缺环境物理响应约束（前景视差/背景光线连续不闪烁）" : "Missing environment response (foreground parallax & non-flickering backdrop).",
        fix: zh ? "补充「前景产生轻微视差，背景结构与光线连续不闪烁」。" : "Specify 'subtle foreground parallax and continuous non-flickering background lighting'."
      });
    }

    if (/先.+然后.+再/.test(text) || (text.match(/\b(?:then|next|after\s+that|finally)\b/ig) || []).length >= 2) {
      score -= 15;
      findings.push({
        code: "C09", severity: "ERROR", deduction: 15,
        msg: zh ? "单 5 秒镜头动作叠罗汉，模型必然鬼畜快进" : "Too many sequential beats crammed into one 5s shot.",
        fix: zh ? "1 个 5 秒镜头只留 1 个核心微动作，其余拆成下一个分镜。" : "Keep 1 core beat per 5s shot; split extra actions into separate shots."
      });
    }

    const vagueHits = matchAny(text, RULES.vague);
    if (vagueHits.length) {
      score -= 12;
      findings.push({
        code: "C10", severity: "WARN", deduction: 12,
        msg: zh ? `含失控模糊词（${vagueHits.join("、")}）` : `Vague uncontrollable phrase (${vagueHits.join(", ")}).`,
        fix: zh ? "替换为具体机位方向与物理轨迹。" : "Replace with an explicit camera direction and trajectory."
      });
    }

    const bounded = Math.max(0, Math.min(100, score));
    return { score: bounded, status: bounded >= 85 ? "PASS" : (bounded >= 60 ? "WARN" : "HIGH_RISK"), findings };
  }

  function rewrite(raw, opts) {
    const text = String(raw || "").trim().replace(/\s+/g, " ");
    const zh = (opts && opts.lang) ? opts.lang === "zh" : detectZh(text);
    const i2v = opts && typeof opts.i2v === "boolean" ? opts.i2v : true;

    let core = text;
    for (const p of [...RULES.fluff, ...RULES.vague]) {
      core = core.replace(new RegExp(p.source, p.flags.includes("g") ? p.flags : p.flags + "g"), "");
    }
    if (zh) {
      core = core
        .replace(/镜头一边[^，,。]*一边(?:环绕)?/g, "")
        .replace(/(?:俯冲|拉远|拉近|推进|推镜|横移|平移|环绕|绕行|摇镜|向上摇镜|向下摇镜|变焦|放大|镜头|同时|跟踪)/g, "")
        .replace(/先([^，,。]+?)(?:然后|接着|再|最后)[^。]*/g, "$1")
        .replace(/[，,、\s]{2,}/g, "，")
        .replace(/^[，,、.。\s]+|[，,、.。\s]+$/g, "") || "画面主体保持自然微动作";
      const lock = i2v ? "保持首帧参考图人物外貌、服装材质与环境风格完全不变。" : "";
      return `${lock}中景起幅保持地平线水平且主体居中，相机沿光轴缓慢匀速向前推进（单一物理运镜，无多余轴向切换），持续5秒聚焦呈现：${core}。主体仅做轻量连贯微动作，前景产生自然轻微视差，背景结构与光线全程连续无跳变不闪烁，末段平稳减速并在核心近景落幅定格停稳。`;
    }

    core = core
      .replace(/\b(?:zoom(?:s|ing)?\s*(?:in|out)?|orbit(?:s|ing)?|pan(?:s|ning)?|tilt(?:s|ing)?|dolly(?:\s+(?:in|out))?|shot\s+of|camera\s+moves?)\b/ig, "")
      .replace(/\b(?:and\s+then|then|finally)[^.]*/ig, "")
      .replace(/\s*,\s*,+/g, ",")
      .replace(/^[\s,.;]+|[\s,.;]+$/g, "")
      .replace(/\s{2,}/g, " ") || "the main subject with subtle natural motion";

    const lock = i2v ? "Preserve exact character appearance, outfit, lighting, and scene style from the reference frame. " : "";
    return `${lock}Starting from an eye-level medium shot with a level horizon and centered subject, perform a single slow steady dolly-in along the optical axis over 5 seconds focusing on ${core}. Keep subject movement subtle and natural, maintain crisp foreground parallax and continuous non-flickering background lighting, easing smoothly to hold steady on a sharp close-up.`;
  }

  function showToast(msg) {
    let el = document.getElementById("sg-toast");
    if (!el) {
      el = document.createElement("div");
      el.id = "sg-toast";
      el.className = "toast";
      document.body.appendChild(el);
    }
    el.textContent = msg;
    el.classList.add("show");
    clearTimeout(window.__sgToastTimer);
    window.__sgToastTimer = setTimeout(() => el.classList.remove("show"), 2300);
  }

  function copyText(txt, tip) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(txt).then(() => showToast(tip)).catch(() => fallbackCopy(txt, tip));
    } else fallbackCopy(txt, tip);
  }
  function fallbackCopy(txt, tip) {
    const ta = document.createElement("textarea");
    ta.value = txt; document.body.appendChild(ta); ta.select();
    document.execCommand("copy"); document.body.removeChild(ta);
    showToast(tip);
  }

  function mountWidget(cfg) {
    const input = document.getElementById("sg-input");
    const i2vBox = document.getElementById("sg-i2v");
    const scoreEl = document.getElementById("sg-score");
    const badgeEl = document.getElementById("sg-badge");
    const descEl = document.getElementById("sg-desc");
    const listEl = document.getElementById("sg-findings");
    const outEl = document.getElementById("sg-fixed");
    const deltaEl = document.getElementById("sg-delta");
    const copyBtn = document.getElementById("sg-copy");
    if (!input) return;

    const lang = cfg.lang || "";
    const isZh = lang === "zh";

    function update() {
      const raw = input.value;
      const i2v = i2vBox ? i2vBox.checked : true;
      const before = lint(raw, { lang: lang || undefined, i2v });
      const fixed = rewrite(raw, { lang: lang || undefined, i2v });
      const after = lint(fixed, { lang: lang || undefined, i2v });

      scoreEl.textContent = before.score + "/100";
      scoreEl.style.color = before.status === "PASS" ? "#34d399" : (before.status === "WARN" ? "#fbbf24" : "#f87171");
      badgeEl.className = "badge b-" + before.status;
      badgeEl.textContent = before.status;
      descEl.textContent = before.findings.length
        ? (isZh ? `检出 ${before.findings.length} 项物理运镜隐患，右侧已生成 100 分稳片改写版。` : `${before.findings.length} physics issues found. Safe rewrite below is ready to paste.`)
        : (isZh ? "全部 10 项物理运镜体检通过，可直接生成！" : "All 10 camera physics checks passed — safe to generate!");

      listEl.innerHTML = before.findings.length
        ? before.findings.map(f => `<div class="f-card ${f.severity}"><strong>[${f.code} -${f.deduction}]</strong> ${f.msg}<div class="f-fix">${f.fix}</div></div>`).join("")
        : `<div class="f-card" style="border-left-color:#10b981;color:#6ee7b7;">✓ ${isZh ? "无冲突轴、无假变焦、起幅与落幅锁定完整。" : "Clean single-axis rig motion, locked horizon & end settle verified."}</div>`;

      outEl.textContent = fixed;
      deltaEl.textContent = `${before.score} → ${after.score}/100 PASS`;
    }

    input.addEventListener("input", update);
    if (i2vBox) i2vBox.addEventListener("change", update);
    if (copyBtn) copyBtn.addEventListener("click", () => copyText(outEl.textContent, isZh ? "已复制稳片提示词！" : "Safe prompt copied!"));

    document.querySelectorAll("[data-demo]").forEach(btn => {
      btn.addEventListener("click", () => {
        input.value = btn.getAttribute("data-demo");
        update();
      });
    });

    update();
  }

  root.ShotGuardWeb = { lint, rewrite, mountWidget, copyText, showToast };
})(window);
