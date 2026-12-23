"""
Generates:
  1. 3 high-resolution dark-mode visual showcase PNGs (one per style, showing all 108 badges)
  2. 1 head-to-head comparison showcase PNG (comparing all 3 styles on real Nuvio stream rows)
  3. 1 interactive HTML previewer (preview.html) with live filename tester & style switcher
"""

import os
import json
import html as html_lib
from pathlib import Path
from playwright.sync_api import sync_playwright
from catalog import GROUPS, BADGES
from build_json import simulate_nuvio_match

ROOT = Path(__file__).resolve().parent
STYLES = [
    ("signature-art",  "Signature · 影院艺术标", "零外框独立精雕 · 满画幅占高 · 还原杜比 / DTS / HDR 棱镜 / 蓝光 / IMAX / 流媒体原生字标"),
    ("mirror-surface", "Mirror · 镜面折射线框",  "源自《留白 · Mirror surface》· 锐利建筑几何前景线框 + 失焦香槟金/玫瑰粉镜面背板 + 仅顶角 3D 透视棱线"),
    ("hk-retro",       "Retro · 港式复古招牌",   "融合《前進》《宇宙》《紅塔》《海燕牌》与香港老招牌 · 六大异形复古原型 + 红印章压角 + 12 款开源复古字库"),
    ("vertigo-neon",   "Vertigo · 眩晕霓虹双影", "红蓝/品红青垂直色散双影 · 交叠白核高能提亮 · 沉浸式视觉眩晕霓虹张力"),
    ("monster-comic",  "Monster · 搞怪手绘怪兽", "灵魂歪扭尖角手写体 · Dolby/HDR/DTS/B站/Netflix/Prime 等经典 Logo 怪兽化 · Signature 级克制高级配色"),
    ("cinema-glass",   "Glass · 液态玻璃胶囊",   "真·全半圆液态玻璃药丸 · 去生硬方框 · 极细顶部玻璃折射高光与语义微光晕"),
    ("floating-logo",  "Floating · 悬浮字标",    "无外框纯悬浮字标 · 统一光学高度与金属渐变 · 95% 满高"),
    ("studio-pro",     "Simple · 极简无框双色",  "彻底去除外框 · 左侧圆润语义色标 + 右侧无框纯白锐利字标，极度清爽"),
    ("pixel-retro",    "Pixel · 无框复古像素",   "彻底去除外框 · 纯粹 16-bit 悬浮像素精灵与街机双色点阵字标 + 1px 暗影描边"),
]

SAMPLE_STREAMS = [
    {
        "title": "沙丘2 · 4K 蓝光原盘 Remux 杜比视界双层 FEL",
        "filename": "Dune.Part.Two.2024.2160p.UHD.BluRay.REMUX.DV.P7.FEL.HDR10+.HEVC.10bit.TrueHD.7.1.Atmos.IMAX.国语.特效字幕.ASS.mkv",
        "meta": "84.6 GB · 72.4 Mbps · FraMeSToR",
    },
    {
        "title": "奥本海默 · Disney+ IMAX Enhanced 杜比全景声",
        "filename": "Oppenheimer.2023.IMAX.Enhanced.2160p.DSNP.WEB-DL.DDP5.1.Atmos.DV.P5.H.265.24fps-FLUX",
        "meta": "24.8 GB · 19.6 Mbps · FLUX",
    },
    {
        "title": "指环王加长版 · 4K 原盘 DTS-HD MA 7.1 国粤双语",
        "filename": "The.Lord.of.the.Rings.Extended.2160p.UHD.BluRay.BDMV.原盘.DTS-HD.MA.7.1.DV.HDR10.国粤双语.双语字幕",
        "meta": "118.2 GB · 66.8 Mbps · BDMV",
    },
    {
        "title": "人生切割术 S02 · Apple TV+ AV1 10-bit 杜比视界 P8",
        "filename": "Severance.S02E01.2160p.ATVP.WEB-DL.DDP5.1.Atmos.DV.P8.1.HDR10+.AV1.10bit-NTb",
        "meta": "6.4 GB · 15.2 Mbps · NTb",
    },
]


def file_uri(p: Path) -> str:
    return p.resolve().as_uri()


def render_style_sheet_html(style_key: str, title: str, subtitle: str) -> str:
    png_dir = ROOT / "assets" / "png" / style_key
    groups_html = []
    for g in GROUPS:
        items = [b for b in BADGES if b["group"] == g["id"]]
        imgs = "".join(
            f'<img class="badge-img" src="{file_uri(png_dir / (b["id"] + ".png"))}" alt="{html_lib.escape(b["name"])}" title="{html_lib.escape(b["name"])}">'
            for b in items
        )
        groups_html.append(f"""
        <div class="group-card">
          <div class="group-header">
            <span class="group-dot" style="background:#{g['color'][3:]};"></span>
            <span class="group-name">{html_lib.escape(g['name_zh'])}</span>
            <span class="group-en">{html_lib.escape(g['name'])}</span>
            <span class="group-count">{len(items)} 枚</span>
          </div>
          <div class="badge-flow">{imgs}</div>
        </div>
        """)

    # Realistic stream preview rows
    streams_html = []
    for s in SAMPLE_STREAMS[:2]:
        m_ids = simulate_nuvio_match(s["filename"])
        b_imgs = "".join(
            f'<img class="stream-badge" src="{file_uri(png_dir / (bid + ".png"))}">'
            for bid in m_ids
        )
        streams_html.append(f"""
        <div class="stream-card">
          <div class="stream-top">
            <span class="stream-title">{html_lib.escape(s['title'])}</span>
            <span class="stream-meta">{html_lib.escape(s['meta'])}</span>
          </div>
          <div class="stream-badges">{b_imgs}</div>
        </div>
        """)

    return f"""<!doctype html>
<html><head><meta charset="utf-8"><style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    width: 1440px;
    background: radial-gradient(circle at 18% 0%, #171D2D 0%, #0A0C12 52%, #07080C 100%);
    color: #F8FAFC;
    font-family: 'Noto Sans SC', 'Segoe UI', 'Bahnschrift', sans-serif;
    padding: 36px 40px 44px;
  }}
  .hero {{
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    padding-bottom: 22px;
    margin-bottom: 24px;
    border-bottom: 1px solid rgba(255,255,255,0.09);
  }}
  .hero h1 {{ font-size: 30px; font-weight: 700; letter-spacing: 0.02em; color: #FFFFFF; }}
  .hero p {{ font-size: 15px; color: #94A3B8; margin-top: 8px; }}
  .pill-stat {{
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 999px;
    padding: 8px 18px;
    font-size: 14px;
    color: #E2E8F0;
    white-space: nowrap;
  }}
  .section-label {{
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #64748B;
    margin-bottom: 12px;
  }}
  .streams-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 14px;
    margin-bottom: 26px;
  }}
  .stream-card {{
    background: rgba(255,255,255,0.035);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 16px;
    padding: 15px 18px;
  }}
  .stream-top {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 12px;
    gap: 10px;
  }}
  .stream-title {{ font-size: 15px; font-weight: 600; color: #F1F5F9; }}
  .stream-meta {{ font-size: 12px; color: #94A3B8; font-family: 'Bahnschrift', monospace; white-space: nowrap; }}
  .stream-badges {{ display: flex; flex-wrap: wrap; align-items: center; gap: 6px; }}
  .stream-badge {{ height: 28px; width: auto; display: block; }}
  .groups-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 14px;
  }}
  .group-card {{
    background: rgba(255,255,255,0.028);
    border: 1px solid rgba(255,255,255,0.075);
    border-radius: 16px;
    padding: 14px 18px 16px;
  }}
  .group-card:nth-child(2),
  .group-card:nth-child(10),
  .group-card:nth-child(13),
  .group-card:nth-child(14),
  .group-card:nth-child(15),
  .group-card:nth-child(21),
  .group-card:nth-child(22) {{ grid-column: span 2; }}
  .group-header {{
    display: flex;
    align-items: center;
    gap: 8px;
    margin-bottom: 12px;
  }}
  .group-dot {{ width: 9px; height: 9px; border-radius: 50%; }}
  .group-name {{ font-size: 15px; font-weight: 700; color: #F1F5F9; }}
  .group-en {{ font-size: 12px; color: #64748B; letter-spacing: 0.05em; }}
  .group-count {{ margin-left: auto; font-size: 12px; color: #94A3B8; background: rgba(255,255,255,0.05); padding: 2px 9px; border-radius: 99px; }}
  .badge-flow {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 8px 10px;
  }}
  .badge-img {{ height: 34px; width: auto; display: block; }}
</style></head>
<body>
  <div class="hero">
    <div>
      <h1>{html_lib.escape(title)}</h1>
      <p>{html_lib.escape(subtitle)}</p>
    </div>
    <div class="pill-stat">352 枚全能大满贯徽章 · 22 个分组 · PNG 128px (4x) + SVG</div>
  </div>
  <div class="section-label">NUVIO / WWPLAYER 选源列表实装效果预览</div>
  <div class="streams-grid">{"".join(streams_html)}</div>
  <div class="section-label">全套 352 枚大满贯徽章一览（按分组优先级排序）</div>
  <div class="groups-grid">{"".join(groups_html)}</div>
</body></html>"""


def render_comparison_html() -> str:
    # Featured signature badges across all categories for crisp 3-way side-by-side comparison
    featured_ids = [
        "res-8k", "res-4k", "res-1080p", "src-uhd-remux", "src-uhd-bdmv", "src-web-dl",
        "vis-dv-hdr10p", "vis-dv", "vis-hdr10p", "vis-hdr-vivid", "dv-p7-fel", "dv-p8",
        "vc-av1", "vc-hevc", "bd-10bit", "aud-atmos-thd", "aud-dtsx", "aud-dtshd-ma",
        "aud-ddp", "aud-flac", "ch-714", "ch-71", "fps-120", "fps-60",
        "ed-imax-e", "ed-criterion", "sp-netflix", "sp-apple", "sp-disney", "sp-bilibili",
        "lang-mc", "sp-viutv", "sp-tvb", "sub-fx", "sfmt-ass", "reg-hk", "qual-diy", "rg-frds", "fan-yyets",
    ]
    blocks = []
    for st_key, st_title, st_sub in STYLES:
        png_dir = ROOT / "assets" / "png" / st_key
        feat_imgs = "".join(
            f'<img class="feat-badge" src="{file_uri(png_dir / (bid + ".png"))}">'
            for bid in featured_ids
        )
        stream_rows = []
        for s in SAMPLE_STREAMS[:2]:
            m_ids = simulate_nuvio_match(s["filename"])
            b_imgs = "".join(
                f'<img class="row-badge" src="{file_uri(png_dir / (bid + ".png"))}">'
                for bid in m_ids
            )
            stream_rows.append(f"""
            <div class="row-box">
              <div class="row-title">{html_lib.escape(s['title'])} <span class="row-meta">{html_lib.escape(s['meta'])}</span></div>
              <div class="row-badges">{b_imgs}</div>
            </div>
            """)
        blocks.append(f"""
        <div class="theme-panel">
          <div class="theme-head">
            <h2>{html_lib.escape(st_title)}</h2>
            <p>{html_lib.escape(st_sub)}</p>
          </div>
          <div class="feat-wall">{feat_imgs}</div>
          <div class="rows-wrap">{"".join(stream_rows)}</div>
        </div>
        """)

    return f"""<!doctype html>
<html><head><meta charset="utf-8"><style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    width: 1440px;
    background: linear-gradient(180deg, #0E111B 0%, #07080D 100%);
    color: #F8FAFC;
    font-family: 'Noto Sans SC', 'Segoe UI', 'Bahnschrift', sans-serif;
    padding: 36px 40px 44px;
  }}
  .top-title {{ margin-bottom: 24px; }}
  .top-title h1 {{ font-size: 32px; font-weight: 800; color: #FFFFFF; }}
  .top-title p {{ font-size: 15px; color: #94A3B8; margin-top: 6px; }}
  .theme-panel {{
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.09);
    border-radius: 20px;
    padding: 22px 26px 24px;
    margin-bottom: 22px;
  }}
  .theme-head {{ margin-bottom: 16px; }}
  .theme-head h2 {{ font-size: 21px; font-weight: 700; color: #FFFFFF; }}
  .theme-head p {{ font-size: 13.5px; color: #94A3B8; margin-top: 4px; }}
  .feat-wall {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 10px 12px;
    padding: 16px 18px;
    background: rgba(0,0,0,0.34);
    border-radius: 14px;
    margin-bottom: 14px;
  }}
  .feat-badge {{ height: 38px; width: auto; display: block; }}
  .rows-wrap {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 12px;
  }}
  .row-box {{
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 12px;
    padding: 12px 15px;
  }}
  .row-title {{ font-size: 13.5px; font-weight: 600; color: #E2E8F0; margin-bottom: 10px; display: flex; justify-content: space-between; }}
  .row-meta {{ font-size: 12px; color: #64748B; font-family: 'Bahnschrift', monospace; }}
  .row-badges {{ display: flex; flex-wrap: wrap; align-items: center; gap: 6px; }}
  .row-badge {{ height: 26px; width: auto; display: block; }}
</style></head>
<body>
  <div class="top-title">
    <h1>CineBadges 旗舰影院徽章包 · 九大视觉方案横向对比</h1>
    <p>全套 352 枚大满贯徽章 · 22 个独立分组 · 兼容 WWPlayer / Nuvio / Fusion / Android TV / iOS（透明 PNG 128px 高清 + 矢量 SVG）</p>
  </div>
  {"".join(blocks)}
</body></html>"""


def write_interactive_preview():
    # Self-contained interactive HTML browser page for the user to inspect & test filenames locally
    badges_js = json.dumps([
        {"id": b["id"], "group": b["group"], "name": b["name"], "pattern": b["pattern"]}
        for b in BADGES
    ], ensure_ascii=False)
    groups_js = json.dumps(GROUPS, ensure_ascii=False)
    html_code = f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>CineBadges 352 旗舰影院徽章包 · 交互预览与正则测试器</title>
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    background: #090B11;
    color: #F8FAFC;
    font-family: 'Noto Sans SC', 'Segoe UI', sans-serif;
    padding: 32px 36px 64px;
    max-width: 1480px;
    margin: 0 auto;
  }}
  h1 {{ font-size: 28px; font-weight: 800; }}
  .sub {{ color: #94A3B8; font-size: 14px; margin-top: 6px; }}
  .toolbar {{
    display: flex; flex-wrap: wrap; gap: 12px; align-items: center;
    margin: 22px 0;
  }}
  .tab {{
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.12);
    color: #CBD5E1;
    padding: 10px 20px;
    border-radius: 999px;
    cursor: pointer;
    font-size: 14px;
    font-weight: 600;
    transition: all .15s;
  }}
  .tab.active {{
    background: #38BDF8;
    border-color: #38BDF8;
    color: #090B11;
  }}
  .tester {{
    background: rgba(255,255,255,0.035);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 16px;
    padding: 18px 20px;
    margin-bottom: 26px;
  }}
  .tester input {{
    width: 100%;
    background: rgba(0,0,0,0.45);
    border: 1px solid rgba(255,255,255,0.14);
    color: #F8FAFC;
    padding: 12px 16px;
    border-radius: 10px;
    font-size: 14px;
    font-family: Consolas, monospace;
    margin-top: 10px;
  }}
  .matched-row {{
    display: flex; flex-wrap: wrap; gap: 8px; align-items: center;
    margin-top: 14px; min-height: 36px;
  }}
  .matched-row img {{ height: 32px; width: auto; }}
  .group {{
    background: rgba(255,255,255,0.028);
    border: 1px solid rgba(255,255,255,0.075);
    border-radius: 16px;
    padding: 16px 20px;
    margin-bottom: 14px;
  }}
  .ghead {{ font-size: 15px; font-weight: 700; margin-bottom: 12px; color: #E2E8F0; }}
  .gflow {{ display: flex; flex-wrap: wrap; gap: 10px 12px; align-items: center; }}
  .gflow img {{ height: 36px; width: auto; cursor: pointer; transition: transform .12s; }}
  .gflow img:hover {{ transform: scale(1.12); }}
</style>
</head>
<body>
  <h1>CineBadges 352 枚大满贯影院徽章包</h1>
  <p class="sub">切换九种视觉主题，或在下方输入任意片源文件名实时测试 Nuvio / WWPlayer 正则匹配效果</p>
  <div class="toolbar">
    <button class="tab active" data-style="signature-art">Signature</button>
    <button class="tab" data-style="mirror-surface">Mirror</button>
    <button class="tab" data-style="hk-retro">Retro</button>
    <button class="tab" data-style="vertigo-neon">Vertigo</button>
    <button class="tab" data-style="monster-comic">Monster</button>
    <button class="tab" data-style="cinema-glass">Glass</button>
    <button class="tab" data-style="floating-logo">Floating</button>
    <button class="tab" data-style="studio-pro">Simple</button>
    <button class="tab" data-style="pixel-retro">Pixel</button>
  </div>
  <div class="tester">
    <div style="font-size:13px;color:#94A3B8;font-weight:700;">实时文件名正则匹配测试（模拟 Nuvio 每组首位命中规则）</div>
    <input id="titleInput" value="Dune.Part.Two.2024.2160p.UHD.BluRay.REMUX.DV.P7.FEL.HDR10+.HEVC.10bit.TrueHD.7.1.Atmos.IMAX.国语.特效字幕-FraMeSToR" />
    <div id="matchedRow" class="matched-row"></div>
  </div>
  <div id="catalog"></div>
<script>
const GROUPS = {groups_js};
const BADGES = {badges_js};
let currentStyle = 'signature-art';

function compileJsRegex(pyPattern) {{
  // Strip Python (?i) inline flag and convert to JS RegExp(..., 'i')
  let p = pyPattern.replace(/^\\(\\?i\\)/, '');
  try {{ return new RegExp(p, 'i'); }} catch (e) {{ return null; }}
}}

function renderCatalog() {{
  const container = document.getElementById('catalog');
  container.innerHTML = GROUPS.map(g => {{
    const items = BADGES.filter(b => b.group === g.id);
    const imgs = items.map(b => `<img src="assets/png/${{currentStyle}}/${{b.id}}.png" title="${{b.name}} (${{b.id}})">`).join('');
    return `<div class="group"><div class="ghead">${{g.name_zh}} · ${{g.name}} (${{items.length}})</div><div class="gflow">${{imgs}}</div></div>`;
  }}).join('');
}}

function runMatch() {{
  const title = document.getElementById('titleInput').value;
  const seen = new Set();
  const hits = [];
  for (const b of BADGES) {{
    if (seen.has(b.group)) continue;
    const rx = compileJsRegex(b.pattern);
    if (rx && rx.test(title)) {{
      hits.push(b);
      seen.add(b.group);
    }}
  }}
  document.getElementById('matchedRow').innerHTML = hits.map(b =>
    `<img src="assets/png/${{currentStyle}}/${{b.id}}.png" title="${{b.name}}">`
  ).join('') || '<span style="color:#64748B;font-size:13px;">未匹配到徽章</span>';
}}

document.querySelectorAll('.tab').forEach(btn => {{
  btn.addEventListener('click', () => {{
    document.querySelectorAll('.tab').forEach(x => x.classList.remove('active'));
    btn.classList.add('active');
    currentStyle = btn.dataset.style;
    renderCatalog();
    runMatch();
  }});
}});
document.getElementById('titleInput').addEventListener('input', runMatch);
renderCatalog();
runMatch();
</script>
</body>
</html>"""
    (ROOT / "preview.html").write_text(html_code, encoding="utf-8")


def render_showcases(only_sheets=None):
    out_dir = ROOT / "previews"
    out_dir.mkdir(parents=True, exist_ok=True)
    write_interactive_preview()

    with sync_playwright() as p:
        exe_candidates = [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        ]
        exe = next((x for x in exe_candidates if os.path.exists(x)), None)
        browser = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
        page = browser.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=1.5)

        # Render comparison sheet
        comp_html = out_dir / "_comp.html"
        comp_html.write_text(render_comparison_html(), encoding="utf-8")
        page.goto(comp_html.resolve().as_uri(), wait_until="networkidle")
        page.screenshot(path=str(out_dir / "showcase-comparison.png"), full_page=True)
        comp_html.unlink(missing_ok=True)
        print("Saved previews/showcase-comparison.png")

        # Render each full 352-badge style sheet (filtered if only_sheets given)
        for st_key, st_title, st_sub in STYLES:
            if only_sheets and st_key not in only_sheets:
                continue
            tmp = out_dir / f"_{st_key}.html"
            tmp.write_text(render_style_sheet_html(st_key, st_title, st_sub), encoding="utf-8")
            page.goto(tmp.resolve().as_uri(), wait_until="networkidle")
            page.screenshot(path=str(out_dir / f"showcase-{st_key}.png"), full_page=True)
            tmp.unlink(missing_ok=True)
            print(f"Saved previews/showcase-{st_key}.png")

        browser.close()


if __name__ == "__main__":
    import sys
    only = set(sys.argv[1:]) if len(sys.argv) > 1 else None
    render_showcases(only_sheets=only)
