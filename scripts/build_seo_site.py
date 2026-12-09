#!/usr/bin/env python3
"""构建 8 页中英双语 Programmatic SEO 在线工具站 + sitemap.xml + robots.txt。"""
from __future__ import annotations

import json
import pathlib
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE_URL = "https://287523023qq-hue.github.io/ai-cinematic-skills"
RELEASE_URL = "https://github.com/287523023qq-hue/camera-prompt-quickcheck/releases/tag/v1.3.0"
TODAY = "2026-12-06"


def nav_html(active: str, zh: bool = False) -> str:
    links = [
        ("index.html", "首页工具" if zh else "Prompt Fixer"),
        ("kling-prompt-checker.html", "Kling"),
        ("runway-camera-prompts.html", "Runway"),
        ("sora-veo-motion-guide.html", "Sora & Veo"),
        ("jimeng-zh.html", "即梦/可灵中文版"),
        ("camera-movements-library.html", "40+ 运镜词库" if zh else "40+ Movements"),
        ("character-consistency-generator.html", "角色锁脸" if zh else "Character Lock"),
    ]
    nav_items = "\n        ".join(
        f'<a href="{href}" class="{"active" if href == active else ""}">{label}</a>'
        for href, label in links
    )
    cta = "免费装插件 v1.3" if zh else "Install Extension"
    return f"""<nav class="nav">
    <div class="nav-in">
      <a href="index.html" class="brand"><span class="brand-mark">SG</span><span>ShotGuard Studio</span></a>
      <div class="nav-links">
        {nav_items}
        <a href="install.html" class="nav-cta">{cta}</a>
      </div>
    </div>
  </nav>"""


def footer_html() -> str:
    return f"""<footer class="footer">
    <div>© 2026 ShotGuard AI Video Prompt Studio · 100% Client-Side, Zero Tracking</div>
    <div class="footer-links">
      <a href="index.html">Prompt Fixer</a>
      <a href="kling-prompt-checker.html">Kling Checker</a>
      <a href="runway-camera-prompts.html">Runway Gen-4</a>
      <a href="sora-veo-motion-guide.html">Sora & Veo 3</a>
      <a href="jimeng-zh.html">即梦/可灵中文工具</a>
      <a href="camera-movements-library.html">40+ Camera Moves</a>
      <a href="character-consistency-generator.html">Character Lock</a>
      <a href="install.html">Browser Extension</a>
      <a href="privacy.html">Privacy Policy</a>
    </div>
  </footer>"""


def wrap_page(
    *,
    filename: str,
    lang: str,
    title: str,
    description: str,
    keywords: str,
    body_html: str,
    faq_items: list[tuple[str, str]],
    extra_script: str = "",
) -> str:
    canonical = f"{BASE_URL}/" if filename == "index.html" else f"{BASE_URL}/{filename}"
    zh = lang == "zh-CN"
    ld_app = {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": title,
        "applicationCategory": "MultimediaApplication",
        "operatingSystem": "Web, Chrome, Microsoft Edge, Firefox",
        "url": canonical,
        "description": description,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
    }
    ld_faq = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in faq_items
        ],
    }
    faq_cards = "\n".join(
        f'<div class="faq-item"><h3>{q}</h3><p>{a}</p></div>'
        for q, a in faq_items
    )
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{description}" />
  <meta name="keywords" content="{keywords}" />
  <link rel="canonical" href="{canonical}" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{description}" />
  <meta property="og:url" content="{canonical}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{title}" />
  <meta name="twitter:description" content="{description}" />
  <link rel="stylesheet" href="assets/studio.css" />
  <script type="application/ld+json">{json.dumps(ld_app, ensure_ascii=False)}</script>
  <script type="application/ld+json">{json.dumps(ld_faq, ensure_ascii=False)}</script>
</head>
<body>
  {nav_html(filename, zh=zh)}
  <main class="wrap">
    {body_html}
    <section class="sec">
      <h2>{"常见问题 (FAQ)" if zh else "Frequently Asked Questions"}</h2>
      <div class="faq-list">{faq_cards}</div>
    </section>
    <section class="cta-strip">
      <div>
        <h2 style="font-size:20px;margin-bottom:6px;">{"想要完整 60 套短剧运镜 + 角色八视图锁脸 + 4 合 1 专业技能套件？" if zh else "Want the Complete 4-in-1 AI Filmmaking & Character Consistency Suite?"}</h2>
        <p style="font-size:13.5px;color:var(--muted);">{"免费在线工具 & Edge/Chrome/Firefox 插件永久免费；如需完整 4 套专业 Agent Skills（运镜合同 + 角色锁脸 + 分镜首帧 + 游戏资产），可一次性买断立省 33%（原价 $14.98，现 $9.99 终身使用）。" if zh else "This web checker & ShotGuard v1.3 browser extension are 100% free forever. Upgrade once for all 4 production AI Agent Skills (Cinematic Shots + Character Lock + Storyboard Visuals + Game Universe) — $9.99 lifetime (Save 33%)."}</p>
      </div>
      <div style="display:flex;gap:10px;flex-wrap:wrap;">
        <a href="https://www.agensi.io/r/CREATOR980D20B?to=/bundles/ai-game-visual-asset-studio-suite&amp;utm_source=shotguard_seo_web" target="_blank" rel="noopener" class="btn btn-amber">{"🔥 解锁 4 合 1 专业套件 · $9.99 (省33%)" if zh else "🔥 Get 4-in-1 Pro Suite · $9.99 (Save 33%)"}</a>
        <a href="install.html" class="btn btn-primary">{"⚡ 免费装浏览器插件 v1.3" if zh else "⚡ Install Free Extension v1.3"}</a>
      </div>
    </section>
    {footer_html()}
  </main>
  <script src="assets/shotguard-web.js"></script>
  {extra_script}
</body>
</html>
"""


def linter_section(
    *,
    default_prompt: str,
    demos: list[tuple[str, str]],
    zh: bool = False,
) -> str:
    demo_btns = "\n".join(
        f'<button type="button" class="chip" data-demo="{p.replace(chr(34), "&quot;")}">{lbl}</button>'
        for lbl, p in demos
    )
    return f"""<section class="grid-2">
      <div class="card">
        <div class="card-title">
          <span>{"① 粘贴你的视频提示词（5ms 本地体检）" if zh else "1. Paste Your AI Video Prompt (5ms Local Linter)"}</span>
          <label style="font-size:12px;color:var(--muted);font-weight:500;display:flex;align-items:center;gap:6px;">
            <input type="checkbox" id="sg-i2v" checked /> {"图生视频首帧锁" if zh else "Image-to-Video Lock"}
          </label>
        </div>
        <div class="demo-row">{demo_btns}</div>
        <textarea id="sg-input">{default_prompt}</textarea>
        <div class="fix-out">
          <div class="fix-out-head">
            <strong style="font-size:13px;color:#6ee7b7;">{"⚡ 一键稳片改写结果" if zh else "⚡ 1-Click Safe Camera Rewrite"}</strong>
            <span id="sg-delta" class="badge b-PASS">100/100</span>
            <button type="button" id="sg-copy" class="btn btn-primary" style="padding:6px 12px;font-size:12px;">{"📋 复制稳片词" if zh else "📋 Copy Safe Prompt"}</button>
          </div>
          <div id="sg-fixed" class="fix-pre"></div>
        </div>
      </div>
      <div class="card">
        <div class="card-title"><span>{"② 10 项物理运镜雷区诊断（C01–C10）" if zh else "2. 10-Point Camera Physics Audit (C01–C10)"}</span></div>
        <div class="score-box">
          <div id="sg-score" class="score-big">--</div>
          <div>
            <span id="sg-badge" class="badge b-WARN">CHECKING</span>
            <p id="sg-desc" style="font-size:13px;color:var(--muted);"></p>
          </div>
        </div>
        <div id="sg-findings" class="findings"></div>
      </div>
    </section>"""


# 40+ curated cinema camera patterns for the SEO library page
CAMERA_MOVES = [
    ("01", "Push / Dolly", "Slow Optical Dolly-In", "光轴缓推聚焦眼神", "Preserve exact appearance from reference frame. Starting from an eye-level medium shot with level horizon and centered subject, perform a slow steady dolly-in along the optical axis over 5 seconds into an eye-level close-up; subtle micro-expression only, continuous lighting, easing gently to hold steady.", "保持首帧参考图人物外貌、服装与场景完全不变。中景起幅保持地平线水平且主体居中，相机沿光轴缓慢匀速向前推进5秒至眼平特写；仅保留微弱呼吸与眼神波动，背景光线连续不闪烁，末段平稳减速定格停稳。"),
    ("02", "Push / Dolly", "Slow Pull-Back Reveal", "缓慢拉远交代环境", "Starting from a centered close-up with level horizon, perform a slow steady dolly-out along the optical axis over 5 seconds to reveal the wide surrounding space; subject shrinks cleanly while remaining sharp, continuous architecture and light, easing gently to rest.", "保持首帧人物与场景一致。从主体近景起幅保持水平，相机沿光轴缓慢匀速向后拉远5秒展开宽阔全景；主体逐渐变小但轮廓清晰，环境结构与光线连贯，末段平稳缓停。"),
    ("03", "Push / Dolly", "Fast Push-In & Brake", "快速冲进末段急刹", "From wide framing centered on subject, camera executes a fast controlled push-in along a straight optical axis over 2.5 seconds into a tight close-up, braking firmly into a rock-steady hold; single sharp action only, zero wall warping.", "远景起幅锁定居中主体，相机沿笔直光轴在2.5秒内快速流畅前冲至近景，末段明显制动减速稳稳定格；仅做单次锐利动作，背景线条不撕裂。"),
    ("04", "Push / Dolly", "Hitchcock Dolly-Zoom (Vertigo)", "希区柯克眩晕变焦", "Classic dolly-zoom vertigo effect: keeping centered subject at constant frame scale, camera smoothly dollys backward while optically zooming in so background perspective stretches dramatically behind rigid subject; eases smoothly to stop.", "经典希区柯克眩晕变焦：主体严格居中不动，相机沿光轴平稳后退的同时反向光学变焦拉近，使主体画面尺度恒定而背景透视强烈拉伸压缩，末段平滑停稳。"),
    ("05", "Truck / Parallax", "Lateral Parallax Truck Left", "滑轨左移建构视差", "Starting from a wide establishing shot with level horizon, perform a steady 6-second lateral truck left past the centered subject; crisp foreground pillars/foliage glide across frame edges creating clear 3D parallax while distant architecture stays rigid, settling cleanly.", "全景起幅保持地平线水平，相机固定高度与朝向平稳匀速向左横移6秒经过主体；近前景柱体/树叶掠过边缘形成强空间视差，远景建筑刚性连续不变形，末段停稳。"),
    ("06", "Truck / Parallax", "Foreground Occlusion Reveal", "遮挡移出揭示主角", "Frame opens partially occluded by dark foreground doorway on the left; steady lateral truck right with level horizon clears occlusion smoothly over 2 seconds with strong foreground parallax to reveal centered subject in a medium shot, holding steady.", "起幅画面左侧被近处深色门框/竹林部分遮挡，地平线水平锁定，相机缓慢匀速向右平移，近前景遮挡2秒内平滑退出画面完整揭示居中主角，末段平稳停稳。"),
    ("07", "Orbit / Arc", "Restrained 180° Semi-Orbit", "180°克制半弧环绕", "Preserve exact face and outfit. With centered subject stationary, camera orbits smoothly right along a wide constant-radius 150-degree arc at eye level, always facing subject; fabric sways softly, rigid continuous background parallax, easing smoothly to rest.", "保持首帧五官与服装一致。主体居中静止不自转，相机保持大半径水平沿弧线缓慢匀速向右绕行约150度始终朝向主体；背景连续透视变化且光线无跳变，末段减速停稳。"),
    ("08", "Orbit / Arc", "45° Product Hero Arc", "电商产品45°精品弧线", "Preserve exact product packaging, logo text, and specular texture 100%. Fixed on tabletop center, camera glides along a smooth constant-radius 45-degree arc at 15-degree elevation over 5 seconds; crisp reflections, rigid silhouette, resting steadily.", "保持首帧产品外包装、文字细节与材质光泽100%不变。产品稳放桌面正中，相机以固定半径与15度俯角沿45度平滑弧线匀速绕拍5秒，柔和棚拍高光自然滑过瓶身，末段停稳。"),
    ("09", "Focus / Tripod", "Locked Tripod Rack Focus", "三脚架零抖动前后景拉焦", "Locked tripod with zero camera movement and rigid framing. Perform a smooth 3-second rack focus from the foreground subject's sharp eyes onto the key object on the background table; foreground softens cleanly while target locks razor-sharp and holds 1s.", "固定机位三脚架完全静止，构图与尺度全程锁死；焦点在3秒内从前景人物清晰双眼平滑拉焦转移至后景桌上的关键道具，前景柔化虚焦，后景目标锐利清晰并定格1秒。"),
    ("10", "Focus / Tripod", "Soft Defocus Into Sharp", "整体虚焦平滑入清", "Completely locked tripod with zero camera shift. Frame begins in soft atmospheric bokeh blur and pulls smoothly over 2.5 seconds into razor-sharp focus on the centered subject; constant lighting, holding crisp for the final second.", "机位与构图完全固定在三脚架上不动，前1.5秒呈柔和焦外虚化，随后2.5秒内平滑对焦转至清晰锐利的居中主体，光线恒定不闪烁并清晰定格1秒。"),
    ("11", "Focus / Tripod", "Optical Zoom-In on Tripod", "固定机位冷静光学变焦", "Stationary tripod with fixed spatial perspective; perform only a slow smooth optical zoom-in over 5 seconds from wide framing to close-up on subject; background perspective remains flat and rigid with constant light, settling cleanly.", "机位与透视位置完全固定在三脚架上不前移，仅平滑缓慢放大光学焦距，5秒内从全景收紧至人物近景；背景透视不变、光线恒定，清晰定格。"),
    ("12", "Focus / Tripod", "Crash-Zoom Accent & Hold", "卡点冲击变焦急刹", "Locked tripod with zero position drift. Hold steady medium shot for 1.5s, execute a snappy controlled optical crash-zoom onto key detail, braking immediately into a razor-sharp 2-second hold with zero background distortion.", "固定三脚架零移动，前1.5秒保持中景稳定，节拍点瞬间执行短促锐利的光学变焦拉近至目标细节，立即制动定格保持2秒，无背景撕裂。"),
    ("13", "Pan / Tilt", "Low-to-High Outfit Reveal Tilt", "低角向上慢摇亮相", "Stationary tripod without dollying; starting on footwear at low angle, perform a slow steady vertical tilt-up over 5 seconds across outfit silhouette, coming cleanly to rest on subject's confident eye-level portrait; rigid vertical lines.", "三脚架机位固定不前进，镜头从脚部低处起幅，缓慢匀速向上垂直摇镜5秒依次扫过服饰剪裁，最终稳稳停在主角眼平面部近景，背景垂直线条不歪斜。"),
    ("14", "Pan / Tilt", "Top-to-Bottom Detail Tilt", "向下慢摇扫过道具细节", "Stationary tripod; slow steady tilt-down over 5 seconds from subject's eyes down to the key prop held in hands; sharp focus maintained across motion, zero unintended camera elevation drop, holding cleanly on the prop.", "固定机位不下降，镜头从面部高处缓慢匀速向下垂直摇镜5秒落至手中关键道具，终点清晰锐利停稳。"),
    ("15", "Vertical / Crane", "Vertical Pedestal Rise", "垂直直线抬升气势", "Starting from a low near-ground camera height, pedestal straight upward smoothly to eye-level medium shot revealing full subject stature; maintain fixed horizontal orientation (not a tilt), rigid architectural verticals, settling smoothly.", "相机从贴近地面低机位起幅，整台机位保持水平朝向不变，沿垂直直线缓慢匀速上升至眼平中景展现气势；避免变成向上摇镜，背景建筑竖线稳定不歪，末段停稳。"),
    ("16", "Vertical / Crane", "Crane Up Into High Overview", "摇臂升起转高位俯视", "Starting eye-level medium on subject, camera rises smoothly along a continuous crane arc while tilting gradually downward into a high-angle wide overview revealing the grand environment; coordinated smooth pacing, coming cleanly to rest.", "从人物眼平中景起幅，相机沿流畅摇臂弧线5秒内缓慢升高并平滑向下调整俯角，落幅于高位俯视全景交代宏大环境，机位与俯角协调连贯停稳。"),
    ("17", "Vertical / Crane", "Crane Down to Eye-Level", "摇臂高位下降回落人物", "From a high-angle wide establishing frame, camera descends steadily along a smooth crane arc leveling out cleanly into an eye-level medium shot of the centered character; coherent facial detail and level horizon at settle.", "从高位俯视全景起幅，相机沿连续摇臂路径缓慢匀速下降并抬平镜头，5秒内精准落回居中主角的眼平中景，地平线最终水平定格。"),
    ("18", "Tracking / Follow", "Backward Lead Tracking", "倒退等速跟拍边走边讲", "Facing approaching subject at eye level, camera dollys smoothly backward matching walking speed to maintain constant medium framing for 5 seconds; locked horizon, continuous passing background, easing gently to stop.", "相机面向迎面走来的主角保持眼平高度与恒定中景距离，以与步速完全一致的速度平稳向后倒退跟拍5秒；主体尺度居中稳定，街景连续后退，末段缓停。"),
    ("19", "Tracking / Follow", "Over-the-Shoulder Follow Behind", "背影恒距尾随探索", "Preserve exact rear outfit details. Positioned at constant eye-level distance directly behind walking subject, camera tracks forward matching pace for 5 seconds; subject stays steadily centered while corridor perspective unfolds smoothly.", "保持首帧背影服饰与发型完全一致。相机位于主体正后方保持恒定距离与眼平高度，同速向前匀速跟拍5秒，主体背影持续居中不忽远忽近，前方空间透视连续展开。"),
    ("20", "Tracking / Follow", "Parallel Side Tracking", "平行侧跟街头漫步", "Camera tracks laterally parallel to walking subject at constant medium distance and level horizon matching walking pace; foreground poles/trees pass cleanly for rhythmic parallax while background lights remain steady and non-flickering.", "相机位于主角正侧面保持固定中景距离与水平地平线，与步速一致平稳平行跟拍5秒；近前景路灯/树影规律掠过产生视差，背景灯光连续不闪烁，末段缓停。"),
    ("21", "Aerial / Drone", "Steady High-Altitude Flyover", "高空恒定高度平稳掠过", "High-altitude aerial drone flyover maintaining strict level horizon, constant altitude, and straight heading gliding steadily over landscape/cityscape for 5 seconds; rigid terrain and building geometry with zero random yaw.", "高空航拍保持地平线绝对水平与恒定高度，沿直线航向平稳匀速飞越城市/山脉5秒，地面结构刚性连续不漂移不乱转。"),
    ("22", "Aerial / Drone", "Ridge-Clear Vertical Rise", "越过前景抬升揭示天际线", "Frame opens occluded by foreground roof/ridge; drone executes a steady straight vertical rise over 5 seconds clearing the edge to unveil sweeping panorama and skyline; strict vertical axis with zero wobble, settling steadily.", "起幅被近处屋顶/山脊遮挡视野，相机沿垂直轴线平稳匀速抬升5秒越过遮挡边缘，宏大展开后方城市全景与辽阔天际线，末段高位停稳。"),
    ("23", "Aerial / Drone", "Wide-Radius Aerial Orbit", "大半径航拍慢速环绕", "Wide-radius high aerial orbit slowly sweeping ~45 degrees around centered landmark, keeping subject anchored in center; grand smooth parallax, distortion-free architecture, easing gently to rest.", "高空远景锁定画面中心地标，相机以大半径、极缓慢匀速沿弧线绕行约45度始终朝向中心，建筑与地形刚性无扭曲，末段缓停。"),
    ("24", "Aerial / Drone", "90° Overhead Top-Down Slow Spin", "正上方90°垂直俯拍慢旋", "Overhead 90-degree top-down camera locked at constant altitude above centered geometric subject; camera performs only a slow steady clockwise roll of ~30 degrees around optical axis; rigid geometry, easing cleanly to stop.", "相机固定于正上方90度绝对垂直俯拍且高度不变，仅围绕画面中心轴缓慢匀速顺时针旋转约30度，地面与构图中心刚性不变形，末段停稳。"),
    ("25", "Specialty / Transitions", "Subtle Documentary Handheld", "克制微手持纪录临场", "Eye-level medium shot locked on subject with subtle low-frequency handheld documentary breathing drift (zero erratic high-frequency shake); subject remains clear and centered, rigid background continuity, stabilizing gently.", "中景眼平起幅锁定主体，加入轻微低频呼吸感手持微动（严禁剧烈高频震动），主体始终清晰居中，背景真实连续不糊边。"),
    ("26", "Specialty / Transitions", "Locked Dutch Tilt Tension", "受控荷兰角倾斜压迫", "Slow steady forward push while holding a deliberate locked 15-degree Dutch tilt horizon (no random rolling); subject stays sharply readable at composition core with palpable psychological tension, settling cleanly.", "机位缓慢前推的同时将地平线受控倾斜约15度并锁定（严禁来回随机滚转），主体清晰稳居构图核心，营造紧张压迫感并停稳。"),
    ("27", "Specialty / Transitions", "First-Person Walking POV", "第一人称稳定主观前进", "First-person POV moving steadily forward along a corridor axis with subtle low-frequency walking bob, gaze locked straight ahead onto destination; continuous rigid walls passing smoothly, no dizzying roll, easing to stop.", "第一人称主观视角沿笔直路径稳定前进，带与步伐同步的轻微低频起伏，视线始终锁定前方目标，两侧墙面连续掠过不眩晕，末段减速停稳。"),
    ("28", "Specialty / Transitions", "Through-Window Indoor Entry", "穿窗入室空间连续（配首尾帧）", "Starting outside an open window, camera tracks smoothly forward along the central axis through the frame into the interior, settling cleanly on the seated subject; coherent lighting transition and rigid window frame (pair with start/end keyframes).", "起幅位于敞开窗外，相机沿窗洞中轴平稳匀速向前平移穿过窗框进入室内落幅在主角身上；内外曝光自然过渡（高风险空间穿越，建议配合首尾帧）。"),
    ("29", "Specialty / Transitions", "Foreground Passerby Wipe", "前景路人掠过隐形转场", "Level medium shot; at 1s a dark-clad foreground passerby walks smoothly left-to-right briefly wiping the frame, clearing cleanly to reveal the centered subject in the exact same continuous street light and backdrop.", "中景稳态水平机位，1秒时近前景深色路人从左向右自然走过短暂遮蔽画面，移出后完整揭示居中主角，街景与光向完全连续不变。"),
    ("30", "Specialty / Transitions", "Locked Cinemagraph Stillness", "固定机位人静景动呼吸感", "Locked tripod with zero camera motion: centered subject stands still and razor-sharp while surrounding crowds, mist, or light trails flow smoothly with subtle motion blur for 5 seconds; rigid architecture, zero flicker.", "三脚架绝对固定不动：居中主体保持静止与五官锐利，周围人群、薄雾或车流光轨呈丝滑轻微动态模糊流动5秒，建筑刚性不变形。"),
]


def build_all() -> None:
    pages: list[tuple[str, str]] = []

    # 1. index.html (Global Hub)
    idx_body = f"""
    <header class="hero">
      <div class="kicker">⚡ 100% Free · Offline Deterministic Engine · v1.3</div>
      <h1>Fix AI Video Camera Drift &amp; 2D Zoom Bugs Before You Burn Credits</h1>
      <p>Paste any Kling, Runway, Sora, Veo, Hailuo, or Jimeng prompt. ShotGuard catches 10 camera-physics failure traps in 5ms and compiles a clean 6-slot Motion Contract ready to paste.</p>
      <div class="hero-actions">
        <a href="install.html" class="btn btn-primary">⚡ Install Free Browser Extension (Edge / Chrome / Firefox)</a>
        <a href="jimeng-zh.html" class="btn">🇨🇳 切换到即梦 / 可灵中文工作台</a>
      </div>
    </header>
    {linter_section(
        default_prompt="A cinematic dynamic epic shot of a samurai in neon rain, zoom in while orbiting and tilting up, 8k masterpiece.",
        demos=[
            ("Sample 1: Dolly+Zoom Warping", "A cinematic dynamic epic shot of a samurai in neon rain, zoom in while orbiting and tilting up, 8k masterpiece."),
            ("Sample 2: Product Logo Melt", "Stunning luxury perfume bottle commercial, random camera movement zooming closely, awesome transition, 4k."),
            ("Sample 3: 中文古风推镜翻车", "电影感大片，8K超高清，镜头一边变焦拉近一边环绕古风白衣女侠，震撼炫酷运镜，先拔剑然后转身飞上屋顶再特写眼神。"),
        ],
        zh=False,
    )}
    <section class="sec">
      <h2>Specialized Free Tools by AI Video Model</h2>
      <p class="sec-sub">Choose your target video generator for model-tuned camera rules, ready-to-paste templates, and consistency workflows.</p>
      <div class="cards-3">
        <a href="kling-prompt-checker.html" class="item-card"><h3>Kling AI Prompt Checker</h3><p>Fix Kling 2D zoom cropping, face drift, and multi-axis collapse with optical dolly contracts.</p></a>
        <a href="runway-camera-prompts.html" class="item-card"><h3>Runway Gen-4 Camera Linter</h3><p>Clean single-axis pan, truck, rack-focus &amp; parallax prompts tuned for Runway Gen-3/Gen-4.</p></a>
        <a href="sora-veo-motion-guide.html" class="item-card"><h3>Sora &amp; Veo 3 Motion Guide</h3><p>Compile physical rig trajectories with pace curves and end-frame holds for Sora &amp; Google Veo.</p></a>
        <a href="jimeng-zh.html" class="item-card"><h3>即梦 / 可灵防废片中文工具</h3><p>专为中文 AI 短剧、漫剧与电商带货打造的 10 项运镜防崩体检与一键改写器。</p></a>
        <a href="camera-movements-library.html" class="item-card"><h3>40+ Cinema Camera Library</h3><p>Filterable bilingual library of 30+ verified physical camera moves with 1-click copy.</p></a>
        <a href="character-consistency-generator.html" class="item-card"><h3>Character Turnaround Lock</h3><p>Generate neutral studio master sheets, 3-view turnarounds, and 3x3 expression grids.</p></a>
      </div>
    </section>
    """
    pages.append(("index.html", wrap_page(
        filename="index.html",
        lang="en",
        title="ShotGuard — Free AI Video Camera Prompt Checker & Fixer (Kling, Runway, Sora, Veo, Jimeng)",
        description="Free offline AI video camera prompt linter and 1-click safe rewriter. Catch 2D zoom traps, multi-axis collisions, and subject drift in Kling, Runway Gen-4, Sora, Veo 3, Hailuo & Jimeng prompts.",
        keywords="ai video prompt checker, kling ai camera prompts, runway gen 4 camera control, sora camera motion, veo 3 prompt fixer, jimeng prompt",
        body_html=idx_body,
        faq_items=[
            ("Why do AI video generators warp faces or zoom flatly like a 2D photo?", "Words like 'cinematic', 'dynamic', and raw 'zoom in' give the model no 3D camera rig trajectory. Replacing raw zoom with a single physical rig motion ('slow steady dolly-in along the optical axis') plus horizon lock and end-frame settle prevents 2D scaling and warping."),
            ("Does ShotGuard send my prompts to any server?", "No. Both this web studio and the ShotGuard browser extension run 100% locally in your browser using deterministic regex rules. Zero data leaves your device."),
            ("Which AI video platforms are supported?", "ShotGuard works for Kling AI, Jimeng / Dreamina, Runway Gen-3/Gen-4, OpenAI Sora, Google Veo / Flow, Hailuo AI, Wan, PixVerse, and Pika."),
        ],
        extra_script='<script>ShotGuardWeb.mountWidget({lang:""});</script>',
    )))

    # 2. kling-prompt-checker.html
    kling_body = f"""
    <header class="hero">
      <div class="kicker">🎬 Kling AI 1.6 / 2.0 Camera Physics Tool</div>
      <h1>Free Kling AI Camera Prompt Checker &amp; 2D-Zoom Fixer</h1>
      <p>Stop wasting Kling credits on warped faces, flat digital zoom, and erratic camera drift. Audit your Kling I2V or T2V prompt in 5ms and rewrite it into a stable physical motion contract.</p>
    </header>
    {linter_section(
        default_prompt="Cinematic epic shot, zoom in fast and orbit around a woman in a red coat in Tokyo rain, dynamic camera, 8k.",
        demos=[
            ("Kling I2V Portrait Drift", "Cinematic epic shot, zoom in fast and orbit around a woman in a red coat in Tokyo rain, dynamic camera, 8k."),
            ("Kling Action Overload", "First she draws her sword then jumps onto the roof and then smiles at the camera, zoom in, stunning masterpiece."),
            ("Kling Clean Dolly (100/100)", "Preserve exact character appearance, outfit, and scene style from the reference frame. Starting from an eye-level medium shot with a level horizon and centered subject, perform a slow steady dolly-in along the optical axis over 5 seconds, subtle foreground parallax and continuous non-flickering lighting, easing smoothly to hold steady on a sharp close-up."),
        ],
        zh=False,
    )}
    <section class="sec">
      <h2>Top 3 Kling AI Camera Prompt Rules That Cut Failed Generations</h2>
      <div class="cards-3">
        <div class="item-card"><h3>1. Never Mix Dolly + Zoom</h3><p>Unless you explicitly specify a Hitchcock dolly-zoom vertigo shot, combining 'push in' and 'zoom' makes Kling stretch walls like rubber.</p></div>
        <div class="item-card"><h3>2. Lock Start Frame Identity</h3><p>In Kling Image-to-Video, start with 'Preserve exact character appearance, outfit, and scene style from reference frame' so the face stays locked past second 3.</p></div>
        <div class="item-card"><h3>3. Specify an End-Frame Hold</h3><p>Kling often accelerates in the final second if no braking curve is given. Append 'easing smoothly and holding steady on the close-up'.</p></div>
      </div>
    </section>
    """
    pages.append(("kling-prompt-checker.html", wrap_page(
        filename="kling-prompt-checker.html",
        lang="en",
        title="Free Kling AI Camera Prompt Checker & Fixer — Stop Face Drift & 2D Zoom | ShotGuard",
        description="Free online Kling AI prompt checker and 1-click safe rewriter. Fix Kling 2D zoom cropping, multi-axis camera warping, and I2V identity drift before burning credits.",
        keywords="kling ai prompt checker, kling ai camera movement prompts, kling i2v prompt fixer, kling camera control guide",
        body_html=kling_body,
        faq_items=[
            ("Why does Kling AI crop like a flat 2D zoom instead of moving in 3D?", "Using the verb 'zoom in' biases Kling toward focal-length scaling. Swap it for 'slow steady dolly-in along the optical axis with subtle foreground parallax'."),
            ("How many camera movements should I put in one 5-second Kling clip?", "Exactly one primary physical axis (e.g., dolly-in, lateral truck, or slow semi-orbit). Stacking 3+ axes causes geometry meltdown."),
        ],
        extra_script='<script>ShotGuardWeb.mountWidget({lang:"en"});</script>',
    )))

    # 3. runway-camera-prompts.html
    runway_body = f"""
    <header class="hero">
      <div class="kicker">🎥 Runway Gen-3 / Gen-4 Motion Contract Linter</div>
      <h1>Runway Gen-4 Camera Control &amp; Motion Prompt Fixer</h1>
      <p>Turn vague adjectives like "cinematic" and "dynamic" into exact physical rig commands (dolly, lateral truck, locked rack focus, crane arc) that Runway executes cleanly on the first take.</p>
    </header>
    {linter_section(
        default_prompt="Dynamic movie quality tracking shot zooming into a sports car while panning and tilting down, ultra realistic 4k.",
        demos=[
            ("Runway Multi-Axis Collision", "Dynamic movie quality tracking shot zooming into a sports car while panning and tilting down, ultra realistic 4k."),
            ("Runway Product Commercial", "Stunning luxury watch commercial, cool camera movement zooming in, masterpiece lighting."),
            ("Runway Locked Rack Focus", "Locked tripod with zero camera movement. Perform a smooth 3-second rack focus from the foreground coffee cup onto the subject's eyes in the background, continuous warm lighting, holding steady."),
        ],
        zh=False,
    )}
    <section class="sec">
      <h2>Copy-Paste Runway Gen-4 Camera Contracts</h2>
      <div class="cards-2">
        <div class="item-card"><h3>Lateral Parallax Truck</h3><div class="code-snippet">Starting from a wide establishing shot with level horizon, perform a steady 6-second lateral truck left past the centered subject; crisp foreground pillars glide across frame edges creating clear 3D parallax while background architecture stays rigid, settling cleanly.</div></div>
        <div class="item-card"><h3>Locked Tripod Rack Focus</h3><div class="code-snippet">Locked tripod with zero camera movement and rigid framing. Perform a smooth 3-second rack focus from foreground subject eyes onto the key object on the background table; continuous non-flickering light, holding sharp for final second.</div></div>
      </div>
    </section>
    """
    pages.append(("runway-camera-prompts.html", wrap_page(
        filename="runway-camera-prompts.html",
        lang="en",
        title="Runway Gen-4 Camera Control Prompt Checker & Templates (Free) | ShotGuard",
        description="Validate and rewrite Runway Gen-3 & Gen-4 camera motion prompts. Eliminate multi-axis warping, buzzword fluff, and unstable endings in 5ms.",
        keywords="runway gen 4 camera control prompts, runway camera motion prompt generator, runway prompt linter, ai video dolly prompt",
        body_html=runway_body,
        faq_items=[
            ("What is the best prompt order for Runway camera motion?", "Lead with start framing + horizon lock, then the single physical rig mechanism and pace curve, then subtle subject motion, foreground parallax, and an explicit end-frame settle."),
            ("Does the ShotGuard browser extension work inside app.runwayml.com?", "Yes! Install ShotGuard v1.3 on Chrome, Edge, or Firefox to get a live floating physics badge directly beside Runway's prompt box."),
        ],
        extra_script='<script>ShotGuardWeb.mountWidget({lang:"en"});</script>',
    )))

    # 4. sora-veo-motion-guide.html
    veo_body = f"""
    <header class="hero">
      <div class="kicker">🌐 OpenAI Sora &amp; Google Veo 3 Camera Physics</div>
      <h1>Sora &amp; Veo 3 Camera Motion Prompt Generator &amp; Checker</h1>
      <p>Keep long-take physics coherent in Sora and Google Veo 3. Catch contradictory rig verbs, missing speed curves, and multi-beat prompt cramming before rendering.</p>
    </header>
    {linter_section(
        default_prompt="Epic sweeping drone shot zooming into a bustling cyberpunk alley, then panning left, then rising up to the sky, 8k cinematic.",
        demos=[
            ("Sora Over-Packed Beats", "Epic sweeping drone shot zooming into a bustling cyberpunk alley, then panning left, then rising up to the sky, 8k cinematic."),
            ("Veo 3 Handheld Drift", "Wild camera following a hiker in misty mountains, amazing stunning dynamic lighting, zoom out."),
            ("Veo 3 Clean Crane Reveal", "Starting eye-level medium on the traveler, camera rises smoothly along a continuous crane arc over 5 seconds while tilting gradually downward into a high-angle wide overview of the valley; rigid terrain continuity, easing cleanly to rest."),
        ],
        zh=False,
    )}
    <section class="sec">
      <h2>High-Stability Prompts for Sora &amp; Veo 3</h2>
      <div class="cards-2">
        <div class="item-card"><h3>High-Altitude Ridge Reveal</h3><div class="code-snippet">Frame opens occluded by dark foreground mountain ridge; drone executes a steady straight vertical rise over 5 seconds clearing the edge to unveil sweeping sunlit valley panorama; strict level horizon, zero wobble, settling steadily.</div></div>
        <div class="item-card"><h3>Backward Lead Tracking</h3><div class="code-snippet">Facing approaching subject at eye level, camera dollys smoothly backward matching walking pace to maintain constant medium framing for 5 seconds; locked horizon, continuous passing streetscape without flicker, easing gently to stop.</div></div>
      </div>
    </section>
    """
    pages.append(("sora-veo-motion-guide.html", wrap_page(
        filename="sora-veo-motion-guide.html",
        lang="en",
        title="Sora & Veo 3 Camera Motion Prompt Generator & Physics Checker | ShotGuard",
        description="Free camera prompt checker and motion contract compiler for OpenAI Sora and Google Veo 3. Prevent mid-clip speed spikes, beat cramming, and horizon drift.",
        keywords="sora camera prompts, veo 3 camera motion prompts, google veo prompt guide, ai video physics linter",
        body_html=veo_body,
        faq_items=[
            ("Why do Sora and Veo shots break when I describe 3 sequential actions?", "Packing 'first X, then Y, finally Z' into a 5-second clip forces unnatural fast-forwarding and morphing. Keep 1 clear beat per shot and stitch multi-beat stories across cuts."),
            ("When should I use start/end keyframes instead of longer text?", "For extreme scale jumps, passing through doorways/windows, or whip-pans to a new subject, provide start and end keyframes rather than writing longer text."),
        ],
        extra_script='<script>ShotGuardWeb.mountWidget({lang:"en"});</script>',
    )))

    # 5. jimeng-zh.html (Chinese High-Intent SEO Page for 即梦 / 可灵 / 海螺)
    zh_body = f"""
    <header class="hero">
      <div class="kicker">🇨🇳 免费在线 · 专为即梦 3.0 / 可灵 2.0 / 海螺 / AI短剧打造</div>
      <h1>即梦 / 可灵防废片运镜体检器与一键改写工具</h1>
      <p>生成前 5 毫秒自动揪出「假变焦 2D 裁切」「多轴运镜打架」「动作叠罗汉」「尾帧飘走」等 10 大烧积分死穴，一键生成 100 分电影级物理运镜提示词。</p>
    </header>
    {linter_section(
        default_prompt="电影感大片，8K超高清，镜头一边变焦拉近一边环绕古风白衣女侠，震撼炫酷运镜，先拔剑然后转身飞上屋顶再特写眼神。",
        demos=[
            ("案例1：古风推镜崩脸", "电影感大片，8K超高清，镜头一边变焦拉近一边环绕古风白衣女侠，震撼炫酷运镜，先拔剑然后转身飞上屋顶再特写眼神。"),
            ("案例2：电商瓶身文字变形", "高级感电商香水视频，镜头随意移动放大看清香水瓶，梦幻光影炫酷转场，大片质感。"),
            ("案例3：赛博街拍穿模", "史诗级动态镜头，俯冲拉远同时横移和向上摇镜，跟踪赛博朋克雨夜街头奔跑的女孩，极致细节。"),
        ],
        zh=True,
    )}
    <section class="sec">
      <h2>即梦 / 可灵少烧积分的 3 条铁律</h2>
      <div class="cards-3">
        <div class="item-card"><h3>1. 严禁裸写「变焦 / 放大」</h3><p>裸写变焦容易触发廉价 2D 照片裁切。请改为物理机位移动：「沿光轴缓慢匀速向前推进，前景产生轻微视差」。</p></div>
        <div class="item-card"><h3>2. 单镜头只留 1 个主运动轴</h3><p>5 秒视频同时塞入「推镜 + 环绕 + 向上摇镜」，人物五官和背景建筑必融化。只选 1 个主运镜，复杂转场改用首尾帧。</p></div>
        <div class="item-card"><h3>3. 首尾双锁（防换脸 &amp; 防飘走）</h3><p>句首写明「保持首帧参考图人物外貌、服装与场景完全不变」，结尾写明「末段平稳减速并落幅定格停稳」。</p></div>
      </div>
    </section>
    """
    pages.append(("jimeng-zh.html", wrap_page(
        filename="jimeng-zh.html",
        lang="zh-CN",
        title="即梦 AI / 可灵 AI 防废片运镜提示词体检与一键改写器（免费在线）| ShotGuard",
        description="免费在线即梦 AI、可灵 AI、海螺 AI 视频运镜提示词防废片工具。5 毫秒检测 10 大翻车雷区，一键改写为高稳定度电影级物理运镜提示词，免注册免翻墙。",
        keywords="即梦运镜提示词, 可灵防废片, 即梦AI提示词生成器, AI短剧运镜, AI视频防崩坏工具, ShotGuard",
        body_html=zh_body,
        faq_items=[
            ("为什么写“电影感、大片质感、8K超高清”反而容易出废片？", "视频生成模型听不懂主观评价词，只识别明确的起幅景别、单一机位运动机制、速度曲线和落幅停稳。删掉空洞修饰词换成物理运镜合同，稳定度会大幅提升。"),
            ("这个工具收费吗？需要注册账号吗？", "完全免费，纯浏览器本地运行，不需要注册账号也不会上传你的任何提示词。还可以免费安装 Edge / Chrome / Firefox 插件直接挂载在即梦和可灵输入框旁边。"),
        ],
        extra_script='<script>ShotGuardWeb.mountWidget({lang:"zh"});</script>',
    )))

    # 6. camera-movements-library.html (30+ Curated Bilingual Camera Moves SEO Magnet)
    cats = ["All"] + list(dict.fromkeys(m[1] for m in CAMERA_MOVES))
    cat_chips = "\n".join(
        f'<button type="button" class="chip {"active" if i == 0 else ""}" data-cat="{c}">{c}</button>'
        for i, c in enumerate(cats)
    )
    lib_json = json.dumps(
        [{"id": m[0], "cat": m[1], "enName": m[2], "zhName": m[3], "en": m[4], "zh": m[5]} for m in CAMERA_MOVES],
        ensure_ascii=False,
    )
    lib_body = f"""
    <header class="hero">
      <div class="kicker">📚 30+ Verified Physical Camera Contracts · Bilingual EN / 中文</div>
      <h1>AI Video Camera Movements Prompt Library (Copy &amp; Paste)</h1>
      <p>Every prompt below passes our 10-point camera physics audit (dolly, parallax truck, locked rack focus, semi-orbit, crane arc, drone reveal &amp; transitions) — tuned for Kling, Runway, Sora, Veo &amp; Jimeng.</p>
    </header>
    <section class="card" style="margin-bottom:20px;">
      <div style="display:flex;gap:12px;flex-wrap:wrap;align-items:center;justify-content:space-between;margin-bottom:12px;">
        <input type="text" id="lib-search" placeholder="Search camera move (e.g. dolly, orbit, rack focus, drone, 推镜, 环绕, 电商)..." style="max-width:460px;" />
        <button type="button" id="lib-lang" class="btn">🌐 Showing: English + 中文</button>
      </div>
      <div class="demo-row" id="lib-cats">{cat_chips}</div>
    </section>
    <section class="cards-2" id="lib-grid"></section>
    """
    lib_script = f"""<script>
    (function() {{
      const MOVES = {lib_json};
      let cat = "All", mode = "both";
      const grid = document.getElementById("lib-grid");
      const search = document.getElementById("lib-search");
      const langBtn = document.getElementById("lib-lang");

      function render() {{
        const q = search.value.trim().toLowerCase();
        const items = MOVES.filter(m => (cat === "All" || m.cat === cat) && (!q || (m.enName + " " + m.zhName + " " + m.cat + " " + m.en + " " + m.zh).toLowerCase().includes(q)));
        grid.innerHTML = items.map(m => `
          <article class="item-card">
            <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;">
              <span class="badge b-PASS">#${{m.id}} · ${{m.cat}}</span>
            </div>
            <h3>${{m.enName}} <span style="color:var(--muted);font-weight:500;font-size:13px;">/ ${{m.zhName}}</span></h3>
            ${{mode !== "zh" ? `<div class="code-snippet">${{m.en}}</div>` : ""}}
            ${{mode !== "en" ? `<div class="code-snippet" style="color:#fde68a;">${{m.zh}}</div>` : ""}}
            <div style="display:flex;gap:8px;flex-wrap:wrap;">
              <button type="button" class="btn btn-primary" style="padding:6px 11px;font-size:12px;" data-cp="${{m.en.replace(/"/g, '&quot;')}}">📋 Copy EN</button>
              <button type="button" class="btn" style="padding:6px 11px;font-size:12px;" data-cp="${{m.zh.replace(/"/g, '&quot;')}}">📋 复制中文</button>
            </div>
          </article>
        `).join("");
        grid.querySelectorAll("[data-cp]").forEach(b => b.addEventListener("click", () => ShotGuardWeb.copyText(b.getAttribute("data-cp"), "Prompt copied!")));
      }}

      document.querySelectorAll("#lib-cats .chip").forEach(c => c.addEventListener("click", () => {{
        cat = c.getAttribute("data-cat");
        document.querySelectorAll("#lib-cats .chip").forEach(x => x.classList.remove("active"));
        c.classList.add("active");
        render();
      }}));
      search.addEventListener("input", render);
      langBtn.addEventListener("click", () => {{
        mode = mode === "both" ? "en" : (mode === "en" ? "zh" : "both");
        langBtn.textContent = mode === "both" ? "🌐 Showing: English + 中文" : (mode === "en" ? "🌐 Showing: English Only" : "🌐 当前仅显示中文");
        render();
      }});
      render();
    }})();
    </script>"""
    pages.append(("camera-movements-library.html", wrap_page(
        filename="camera-movements-library.html",
        lang="en",
        title="30+ AI Video Camera Movement Prompts Library (Dolly, Orbit, Rack Focus, Drone) | ShotGuard",
        description="Free bilingual library of 30+ verified cinema camera movement prompts for Kling AI, Runway Gen-4, Sora, Veo 3, and Jimeng. Filter by category and copy in 1 click.",
        keywords="ai video camera movements list, camera movement prompts, dolly zoom prompt, rack focus ai video, 电影运镜提示词库",
        body_html=lib_body,
        faq_items=[
            ("How do I customize these prompts for my own reference image?", "Paste any template directly into Kling, Runway, Sora, Veo, or Jimeng alongside your reference image, and swap generic words like 'subject' or 'doorway' with what is visible in your frame."),
            ("Why do some transitions recommend start and end keyframes?", "Pass-through shots (through windows/doors) require 3D geometry the model cannot infer from one image alone. Supplying start and end keyframes prevents morphing."),
        ],
        extra_script=lib_script,
    )))

    # 7. character-consistency-generator.html
    char_body = f"""
    <header class="hero">
      <div class="kicker">🧬 Free Character Consistency Studio · EN &amp; 中文</div>
      <h1>AI Character Turnaround &amp; Consistency Lock Sheet Generator</h1>
      <p>Stop characters from changing faces between shots. Lock immutable facial, hair, and palette anchors once, then generate studio master sheets, 3-view turnarounds, and 3×3 expression grids ready for Kling, Jimeng &amp; Runway I2V.</p>
    </header>
    <section class="card" style="margin-bottom:20px;">
      <div class="cards-2" style="margin-bottom:14px;">
        <div><label style="display:block;font-size:12px;color:var(--muted);margin-bottom:5px;">Character Role &amp; Age / 角色身份年龄</label><input type="text" id="ch-role" value="24-year-old stoic martial arts swordswoman, tall athletic build" /></div>
        <div><label style="display:block;font-size:12px;color:var(--muted);margin-bottom:5px;">Immutable Face Anchors / 面部不可变锚点</label><input type="text" id="ch-face" value="oval porcelain face, sharp amber phoenix eyes, tiny mole beneath right eye, straight brows, neutral closed lips" /></div>
        <div><label style="display:block;font-size:12px;color:var(--muted);margin-bottom:5px;">Hair &amp; Ornaments / 发型与发饰</label><input type="text" id="ch-hair" value="waist-length jet-black high ponytail fastened with a silver cloud hair crown, two loose wispy front strands" /></div>
        <div><label style="display:block;font-size:12px;color:var(--muted);margin-bottom:5px;">Outfit Layers &amp; 3-Color Palette / 服装材质与三色板</label><input type="text" id="ch-outfit" value="matte moon-white high-collar narrow-sleeve robe over obsidian inner tunic, deep teal leather waist belt with silver clasp and one jade pendant" /></div>
      </div>
      <button type="button" id="ch-gen" class="btn btn-primary">⚡ Generate 4-Asset Character Lock Pack</button>
    </section>
    <section class="cards-2" id="ch-out"></section>
    """
    char_script = """<script>
    (function() {
      function gen() {
        const role = document.getElementById("ch-role").value.trim();
        const face = document.getElementById("ch-face").value.trim();
        const hair = document.getElementById("ch-hair").value.trim();
        const outfit = document.getElementById("ch-outfit").value.trim();
        const anchor = `IMMUTABLE CHARACTER ANCHOR: ${role}; Face: ${face}; Hair: ${hair}; Outfit & Palette: ${outfit}.`;
        const cards = [
          {
            title: "1. Neutral Studio Master Portrait (Generate First & Freeze)",
            text: `${anchor} Full-body front-facing standing pose, arms slightly away from sides, eye-level framing, neutral relaxed expression with lips gently closed. Even soft studio lighting (NO dramatic side shadows baked onto face), plain seamless light-gray background. Realistic 35mm cinema texture, no text, no watermark.`
          },
          {
            title: "2. 3-View Orthographic Turnaround Sheet (Attach Master Ref)",
            text: `Strictly preserve 100% facial identity, hair ornaments, outfit layers, and exact accessory count from the attached Master reference image. ${anchor} 16:9 horizontal character model sheet showing front view, 90-degree side profile, and back view aligned on identical head/feet baselines. Even soft studio light, plain light-gray seamless backdrop, no text labels.`
          },
          {
            title: "3. 3×3 Expression Sheet (For Close-Up I2V Shots)",
            text: `Use the attached Master portrait as the sole identity source; modify ONLY facial muscles and gaze while locking face shape, hairline, ornaments, and rendering style. ${anchor} Clean 3x3 grid of close-up portraits on plain light-gray backdrop: calm neutral, subtle smirk, startled, restrained tears, fierce anger, warm smile, pensive frown, alert side glance, determined resolve. No text.`
          },
          {
            title: "4. Video I2V Identity Lock Prefix (Paste Into Kling/Runway/Jimeng)",
            text: `Preserve exact character identity (${role}, ${face}, ${hair}, ${outfit}) from the reference frame with zero facial morphing, zero outfit palette drift, and exact accessory count preserved throughout the shot.`
          }
        ];
        const out = document.getElementById("ch-out");
        out.innerHTML = cards.map((c, idx) => `
          <div class="item-card">
            <h3>${c.title}</h3>
            <div class="code-snippet" id="ch-pre-${idx}"></div>
            <button type="button" class="btn btn-primary" style="padding:6px 12px;font-size:12px;align-self:flex-start;" data-idx="${idx}">📋 Copy Prompt</button>
          </div>
        `).join("");
        cards.forEach((c, idx) => { document.getElementById("ch-pre-" + idx).textContent = c.text; });
        out.querySelectorAll("[data-idx]").forEach(b => b.addEventListener("click", () => {
          ShotGuardWeb.copyText(document.getElementById("ch-pre-" + b.getAttribute("data-idx")).textContent, "Character lock prompt copied!");
        }));
      }
      document.getElementById("ch-gen").addEventListener("click", gen);
      gen();
    })();
    </script>"""
    pages.append(("character-consistency-generator.html", wrap_page(
        filename="character-consistency-generator.html",
        lang="en",
        title="Free AI Character Consistency & Turnaround Sheet Prompt Generator | ShotGuard",
        description="Generate studio master portraits, 3-view orthographic turnarounds, 3x3 expression grids, and I2V identity lock prefixes for consistent AI characters in Kling, Jimeng & Runway.",
        keywords="ai character consistency prompt generator, character turnaround sheet prompt, model sheet prompt, AI短剧角色一致性三视图",
        body_html=char_body,
        faq_items=[
            ("Why should the master portrait use flat neutral studio lighting?", "Dramatic shadows or neon side-lighting get 'baked' into the character's identity when generating turnaround angles, causing face distortion in other scenes."),
            ("How do I keep a character consistent across 10 video clips?", "Freeze 1 studio master image first, derive a 3-view turnaround and expression sheet from it, and feed the matching angle image + identity lock prefix into each I2V shot."),
        ],
        extra_script=char_script,
    )))

    # 8. install.html (Browser Extension & Userscript Install Hub)
    install_body = f"""
    <header class="hero">
      <div class="kicker">🧩 ShotGuard v1.3.0 · Zero Permissions · 100% Local</div>
      <h1>Install ShotGuard AI Video Prompt Copilot</h1>
      <p>Run 5ms camera physics checks and 1-click safe rewrites directly inside Kling, Jimeng, Dreamina, Runway, Sora, Veo, Hailuo, Wan, PixVerse, Pika, ChatGPT &amp; Claude.</p>
    </header>
    <section class="cards-3">
      <div class="item-card">
        <span class="badge b-PASS">Chrome &amp; Microsoft Edge (MV3)</span>
        <h3>Chromium Store Package v1.3.0</h3>
        <p>Load directly in Chrome, Edge, Arc, or Brave via Developer Mode — or install from official store listings.</p>
        <a href="https://github.com/287523023qq-hue/camera-prompt-quickcheck/releases/download/v1.3.0/shotguard-chrome-edge-store-v1.3.0.zip" class="btn btn-primary" style="justify-content:center;">⬇ Download Chrome/Edge Zip</a>
      </div>
      <div class="item-card">
        <span class="badge b-PASS">Mozilla Firefox (AMO Ready)</span>
        <h3>Firefox Add-on Package v1.3.0</h3>
        <p>Built with MV3 gecko manifest &amp; explicit zero-data-collection declaration for Firefox 109+.</p>
        <a href="https://github.com/287523023qq-hue/camera-prompt-quickcheck/releases/download/v1.3.0/shotguard-firefox-addons-v1.3.0.zip" class="btn btn-primary" style="justify-content:center;">⬇ Download Firefox Zip</a>
      </div>
      <div class="item-card">
        <span class="badge b-WARN">Safari / Any Browser</span>
        <h3>Tampermonkey Userscript</h3>
        <p>Single-file userscript (34 KB) that works in Tampermonkey or Violentmonkey across any desktop browser.</p>
        <a href="https://github.com/287523023qq-hue/camera-prompt-quickcheck/releases/download/v1.3.0/shotguard.user.js" class="btn" style="justify-content:center;">⬇ Install shotguard.user.js</a>
      </div>
    </section>
    <section class="sec">
      <h2>30-Second Manual Install (Chrome / Edge)</h2>
      <div class="card">
        <ol style="padding-left:20px;color:var(--muted);display:grid;gap:8px;font-size:14px;">
          <li>Download <a href="{RELEASE_URL}">ShotGuard v1.3.0</a> and unzip the folder.</li>
          <li>Open <code>chrome://extensions</code> or <code>edge://extensions</code> and enable <strong>Developer Mode</strong>.</li>
          <li>Click <strong>Load Unpacked</strong> and select the unzipped folder. Open Kling, Jimeng, Runway, Sora, or Veo — the floating ShotGuard pill appears automatically!</li>
        </ol>
      </div>
    </section>
    """
    pages.append(("install.html", wrap_page(
        filename="install.html",
        lang="en",
        title="Install ShotGuard v1.3 — Chrome, Edge, Firefox & Tampermonkey AI Video Copilot",
        description="Download and install ShotGuard v1.3 for Chrome, Microsoft Edge, Firefox, or Tampermonkey. Live camera prompt checking inside Kling, Jimeng, Runway, Sora, Veo & Hailuo.",
        keywords="shotguard chrome extension, kling ai browser extension, runway prompt extension, edge addon ai video",
        body_html=install_body,
        faq_items=[
            ("What permissions does ShotGuard require?", "Zero broad permissions — no browsing history, no cookies, no storage sync, and no external network requests. It only injects a local Shadow-DOM helper widget on supported AI video generator pages."),
            ("Is the source code open for inspection?", "Yes, full MIT-licensed source code is publicly auditable on GitHub at 287523023qq-hue/camera-prompt-quickcheck."),
        ],
    )))

    for fname, html in pages:
        (ROOT / fname).write_text(html, encoding="utf-8")

    # Build sitemap.xml covering all 10 public canonical URLs
    sitemap_entries = [
        ("", "1.0"),
        ("kling-prompt-checker.html", "0.9"),
        ("runway-camera-prompts.html", "0.9"),
        ("sora-veo-motion-guide.html", "0.9"),
        ("jimeng-zh.html", "0.9"),
        ("camera-movements-library.html", "0.9"),
        ("character-consistency-generator.html", "0.85"),
        ("install.html", "0.85"),
        ("partner.html", "0.6"),
        ("privacy.html", "0.4"),
    ]
    urls_xml = "\n".join(
        f"""  <url>
    <loc>{BASE_URL}/{path}</loc>
    <lastmod>{TODAY}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>{prio}</priority>
  </url>"""
        for path, prio in sitemap_entries
    )
    (ROOT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls_xml}\n</urlset>\n',
        encoding="utf-8",
    )
    (ROOT / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nSitemap: {BASE_URL}/sitemap.xml\n",
        encoding="utf-8",
    )
    print(f"BUILT_SEO_PAGES: {len(pages)} + sitemap.xml + robots.txt")


if __name__ == "__main__":
    build_all()
