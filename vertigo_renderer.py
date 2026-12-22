"""
CineBadges — Theme #6: Vertigo Neon (眩晕霓虹双影风)
Inspired by authentic vertical-diagonal chromatic anaglyph / optical double-vision typography:
  - Heavy, clean geometric letterforms & bespoke vector emblems split vertically-diagonally
    into high-contrast opposing neon channels (e.g. Electric Magenta + Cyber Cyan),
  - Exact SVG <feComposite operator="in"> geometric intersection forms a razor-sharp
    blazing neon-white anchor core flanked by vivid top/bottom chromatic overhangs,
  - Subtle outer dual-channel neon bloom & faint secondary echo shimmer for genuine
    hypnotic vertigo depth while staying 100% crisp at 22-28dp in-app card height!
"""

import os
import json
import html as html_lib
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
from catalog import BADGES

ROOT = Path(__file__).resolve().parent
CANVAS_H = 190
TARGET_H = 128

# Opposing high-contrast chromatic vertigo neon pairs (approx 150-180 deg apart on hue wheel!)
# (top_neon, bottom_neon, core_hex)
GROUP_PALETTES = {
    "gr":    ("#FF1A75", "#00E5FF", "#FFFFFF"),  # Classic Hot Magenta + Electric Cyan
    "gs":    ("#FF2A85", "#00E8FF", "#FFFFFF"),  # Cyber Rose + Laser Cyan
    "gdisc": ("#FF3D7F", "#38BDF8", "#FFFFFF"),  # Neon Pink + Cobalt Cyan
    "gv":    ("#FF1E6E", "#00F0FF", "#FFFFFF"),  # Pure Anaglyph Magenta + Cyan
    "gdv":   ("#E024FF", "#00F5D4", "#FFFFFF"),  # Ultraviolet + Neon Aqua
    "gvc":   ("#B829FF", "#00FF9D", "#FFFFFF"),  # Acid Violet + Cyber Mint
    "gctn":  ("#FF3366", "#00D9FF", "#FFFFFF"),  # Crimson Neon + Sky Cyan
    "gbd":   ("#FF2A6D", "#05D9E8", "#FFFFFF"),  # Synthwave Pink + Cyan
    "gcs":   ("#FF5E1A", "#00E5FF", "#FFFFFF"),  # Solar Flame + Electric Cyan
    "ga":    ("#FF2E63", "#08F7FE", "#FFFFFF"),  # Sonic Crimson + Ice Neon
    "gc":    ("#FF4D94", "#00E1FF", "#FFFFFF"),  # Neon Coral + Cyan
    "gfps":  ("#FF1E8E", "#39FF14", "#FFFFFF"),  # Hot Pink + Laser Green
    "ged":   ("#FF1F7A", "#FFD60A", "#FFFFFF"),  # Magenta + Electric Gold
    "gsp":   ("#FF176B", "#00E5FF", "#FFFFFF"),  # Iconic Streaming Vertigo
    "gla":   ("#FF3377", "#00F5C4", "#FFFFFF"),  # Rose Neon + Mint Cyan
    "gsub":  ("#FF247C", "#00E5FF", "#FFFFFF"),  # Hot Rose + Electric Cyan
    "gsfmt": ("#C82BFF", "#00F0FF", "#FFFFFF"),  # Neon Purple + Cyan
    "gsubm": ("#FF3879", "#00D4FF", "#FFFFFF"),  # Neon Coral + Azure
    "greg":  ("#FF206E", "#FFEA00", "#FFFFFF"),  # Neon Ruby + Laser Yellow
    "gqual": ("#FF0080", "#00FFAA", "#FFFFFF"),  # Neon Fuchsia + Cyber Emerald
    "grg":   ("#D91EFF", "#00E5FF", "#FFFFFF"),  # Electric Orchid + Cyan
    "gfan":  ("#FF2A85", "#22D3EE", "#FFFFFF"),  # Pink Neon + Aqua
}

# Bespoke icon overrides for signature recognition inside the vertigo filter
def has_cjk(text: str) -> bool:
    return any("\u4e00" <= ch <= "\u9fff" for ch in text)


def _vertigo_icon_paths(badge: dict) -> str:
    """Returns crisp solid white vector paths (viewBox 0 0 60 60) that inherit the vertigo optical split!"""
    bid = badge["id"]
    icon = badge.get("icon", "star")

    if icon == "dolby" or bid.startswith("dv-") or "dv" in bid and badge["group"] == "gv":
        return """<svg width="64" height="50" viewBox="0 0 76 54" fill="none">
          <path d="M2 3H18C31 3 36.8 13 36.8 27C36.8 41 31 51 18 51H2V3Z" fill="#FFFFFF"/>
          <path d="M74 3H58C45 3 39.2 13 39.2 27C39.2 41 45 51 58 51H74V3Z" fill="#FFFFFF"/>
        </svg>"""
    if icon == "dts":
        return """<svg width="56" height="54" viewBox="0 0 60 58" fill="none">
          <circle cx="14" cy="29" r="9" fill="#FFFFFF"/>
          <path d="M28 16C36 22 36 36 28 42" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round"/>
          <path d="M40 7C53 17 53 41 40 51" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round"/>
        </svg>"""
    if icon == "prism":
        return """<svg width="56" height="54" viewBox="0 0 60 58" fill="none">
          <rect x="4" y="18" width="9" height="22" rx="4.5" fill="#FFFFFF"/>
          <rect x="18" y="10" width="9" height="38" rx="4.5" fill="#FFFFFF"/>
          <rect x="32" y="4" width="9" height="50" rx="4.5" fill="#FFFFFF"/>
          <rect x="46" y="14" width="9" height="30" rx="4.5" fill="#FFFFFF"/>
        </svg>"""
    if icon == "disc":
        return """<svg width="54" height="54" viewBox="0 0 60 60" fill="none">
          <circle cx="30" cy="30" r="23" stroke="#FFFFFF" stroke-width="8"/>
          <circle cx="30" cy="30" r="7" fill="#FFFFFF"/>
        </svg>"""
    if icon == "remux":
        return """<svg width="54" height="54" viewBox="0 0 60 60" fill="none">
          <polygon points="30,4 56,30 30,56 4,30" stroke="#FFFFFF" stroke-width="7.5" stroke-linejoin="round"/>
          <polygon points="30,17 43,30 30,43 17,30" fill="#FFFFFF"/>
        </svg>"""
    if icon == "sp_nf":
        return """<svg width="42" height="56" viewBox="0 0 46 60" fill="none">
          <path d="M5 56V4H16.5L29.5 34V4H41V56H29.5L16.5 26V56H5Z" fill="#FFFFFF"/>
        </svg>"""
    if icon == "sp_bili":
        return """<svg width="58" height="54" viewBox="0 0 64 58" fill="none">
          <path d="M18 5L26 14M46 5L38 14" stroke="#FFFFFF" stroke-width="6.5" stroke-linecap="round"/>
          <rect x="6" y="15" width="52" height="36" rx="10" stroke="#FFFFFF" stroke-width="7.5"/>
          <rect x="19" y="27" width="7" height="11" rx="3.5" fill="#FFFFFF"/>
          <rect x="38" y="27" width="7" height="11" rx="3.5" fill="#FFFFFF"/>
        </svg>"""
    if icon == "sp_disney":
        return """<svg width="54" height="52" viewBox="0 0 60 56" fill="none">
          <path d="M6 40C16 14 40 10 54 24" stroke="#FFFFFF" stroke-width="7.5" stroke-linecap="round"/>
          <path d="M44 4L47.5 13L56 16.5L47.5 20L44 29L40.5 20L32 16.5L40.5 13L44 4Z" fill="#FFFFFF"/>
        </svg>"""
    if icon == "tv":
        return """<svg width="56" height="52" viewBox="0 0 62 56" fill="none">
          <rect x="5" y="7" width="52" height="34" rx="8" stroke="#FFFFFF" stroke-width="7.5"/>
          <line x1="18" y1="50" x2="44" y2="50" stroke="#FFFFFF" stroke-width="7.5" stroke-linecap="round"/>
        </svg>"""
    if icon == "sub":
        return """<svg width="56" height="50" viewBox="0 0 62 52" fill="none">
          <rect x="5" y="6" width="52" height="40" rx="9" stroke="#FFFFFF" stroke-width="7.5"/>
          <line x1="16" y1="24" x2="34" y2="24" stroke="#FFFFFF" stroke-width="6.5" stroke-linecap="round"/>
          <line x1="16" y1="35" x2="44" y2="35" stroke="#FFFFFF" stroke-width="6.5" stroke-linecap="round"/>
        </svg>"""
    if icon == "chip":
        return """<svg width="52" height="52" viewBox="0 0 60 60" fill="none">
          <rect x="13" y="13" width="34" height="34" rx="7" stroke="#FFFFFF" stroke-width="7"/>
          <rect x="23" y="23" width="14" height="14" rx="3" fill="#FFFFFF"/>
          <path d="M23 4V11M37 4V11M23 49V56M37 49V56M4 23H11M4 37H11M49 23H56M49 37H56" stroke="#FFFFFF" stroke-width="6.5" stroke-linecap="round"/>
        </svg>"""
    if icon == "star":
        return """<svg width="50" height="50" viewBox="0 0 60 60" fill="none">
          <path d="M30 4L36.5 23.5L56 30L36.5 36.5L30 56L23.5 36.5L4 30L23.5 23.5L30 4Z" fill="#FFFFFF"/>
        </svg>"""
    if icon == "fps":
        return """<svg width="52" height="52" viewBox="0 0 60 60" fill="none">
          <circle cx="30" cy="30" r="22" stroke="#FFFFFF" stroke-width="7.5"/>
          <polygon points="24,18 43,30 24,42" fill="#FFFFFF"/>
        </svg>"""
    if icon == "web" or icon == "sp_play":
        return """<svg width="52" height="52" viewBox="0 0 60 60" fill="none">
          <circle cx="30" cy="30" r="22" stroke="#FFFFFF" stroke-width="7.5"/>
          <polygon points="24,18 42,30 24,42" fill="#FFFFFF"/>
        </svg>"""
    if icon == "speaker" or icon == "wave":
        return """<svg width="54" height="52" viewBox="0 0 60 56" fill="none">
          <path d="M6 19H18L32 7V49L18 37H6V19Z" fill="#FFFFFF"/>
          <path d="M40 18C47 23 47 33 40 38" stroke="#FFFFFF" stroke-width="7.5" stroke-linecap="round"/>
          <path d="M48 10C58 18 58 38 48 46" stroke="#FFFFFF" stroke-width="7.5" stroke-linecap="round"/>
        </svg>"""
    if icon == "lang":
        return """<svg width="52" height="52" viewBox="0 0 60 60" fill="none">
          <path d="M8 10H52V40H26L14 52V40H8V10Z" stroke="#FFFFFF" stroke-width="7" stroke-linejoin="round"/>
        </svg>"""
    if icon == "warn":
        return """<svg width="52" height="50" viewBox="0 0 60 56" fill="none">
          <path d="M30 6L55 50H5L30 6Z" stroke="#FFFFFF" stroke-width="7" stroke-linejoin="round"/>
          <line x1="30" y1="21" x2="30" y2="34" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round"/>
          <circle cx="30" cy="43" r="4" fill="#FFFFFF"/>
        </svg>"""
    return ""


def build_vertigo_filter_svg(uid: str, col_a: str, col_b: str, core: str, dx: float = 2.0, dy: float = 6.2) -> str:
    """
    True Chromatic Vertigo Anaglyph SVG Filter:
      - Layer A shifted (-dx, -dy) in vibrant Neon A
      - Layer B shifted (+dx, +dy) in vibrant Neon B
      - Faint secondary vertigo echo at 1.9x shift (opacity 0.24) for authentic optical dizziness
      - Exact geometric overlap (offA ∩ offB) rendered in crisp blazing Neon Core (#FFFFFF)
        with subtle dark hair-gap / chromatic bloom so it stays hyper-legible on dark cards!
    """
    return f"""
    <svg width="0" height="0" style="position:absolute;width:0;height:0;overflow:hidden">
      <defs>
        <filter id="vf_{uid}" x="-28%" y="-45%" width="156%" height="190%" color-interpolation-filters="sRGB">
          <!-- Primary Vertical-Diagonal Vertigo Split -->
          <feOffset in="SourceAlpha" dx="{-dx:.2f}" dy="{-dy:.2f}" result="offA"/>
          <feFlood flood-color="{col_a}" flood-opacity="1" result="flA"/>
          <feComposite in="flA" in2="offA" operator="in" result="layA"/>

          <feOffset in="SourceAlpha" dx="{dx:.2f}" dy="{dy:.2f}" result="offB"/>
          <feFlood flood-color="{col_b}" flood-opacity="1" result="flB"/>
          <feComposite in="flB" in2="offB" operator="in" result="layB"/>

          <!-- Secondary faint dizzy double-vision echo -->
          <feOffset in="SourceAlpha" dx="{-dx*2.05:.2f}" dy="{-dy*1.85:.2f}" result="offA2"/>
          <feFlood flood-color="{col_a}" flood-opacity="0.30" result="flA2"/>
          <feComposite in="flA2" in2="offA2" operator="in" result="echoA"/>

          <feOffset in="SourceAlpha" dx="{dx*2.05:.2f}" dy="{dy*1.85:.2f}" result="offB2"/>
          <feFlood flood-color="{col_b}" flood-opacity="0.30" result="flB2"/>
          <feComposite in="flB2" in2="offB2" operator="in" result="echoB"/>

          <!-- Soft neon glow halo behind split channels -->
          <feGaussianBlur in="layA" stdDeviation="3.4" result="glowA0"/>
          <feComponentTransfer in="glowA0" result="glowA">
            <feFuncA type="linear" slope="0.58"/>
          </feComponentTransfer>
          <feGaussianBlur in="layB" stdDeviation="3.4" result="glowB0"/>
          <feComponentTransfer in="glowB0" result="glowB">
            <feFuncA type="linear" slope="0.58"/>
          </feComponentTransfer>

          <!-- Exact geometric overlap (offA ∩ offB) = blazing high-contrast core -->
          <feComposite in="offA" in2="offB" operator="in" result="inter"/>
          <feFlood flood-color="{core}" flood-opacity="1" result="flCore"/>
          <feComposite in="flCore" in2="inter" operator="in" result="coreLay"/>

          <!-- Subtle inner neon sheen on core -->
          <feMerge>
            <feMergeNode in="glowA"/>
            <feMergeNode in="glowB"/>
            <feMergeNode in="echoA"/>
            <feMergeNode in="echoB"/>
            <feMergeNode in="layA"/>
            <feMergeNode in="layB"/>
            <feMergeNode in="coreLay"/>
          </feMerge>
        </filter>
      </defs>
    </svg>
    """


BASE_CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body {
  background: transparent;
  -webkit-font-smoothing: antialiased;
  text-rendering: geometricPrecision;
}
.v-wrap {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  height: 190px;
  padding: 26px 34px;
  background: transparent;
}
.v-inner {
  display: inline-flex;
  align-items: center;
  gap: 14px;
  color: #FFFFFF;
}
.v-txt {
  font-family: 'Arial Rounded MT Bold', 'Segoe UI Black', 'Arial Black', 'Bahnschrift', sans-serif;
  font-weight: 900;
  color: #FFFFFF;
  line-height: 0.96;
  letter-spacing: 0.02em;
  white-space: nowrap;
}
.v-cjk {
  font-family: 'Noto Sans SC', 'Microsoft YaHei', sans-serif;
  font-weight: 900;
  color: #FFFFFF;
  line-height: 1.0;
  letter-spacing: 0.05em;
  white-space: nowrap;
}
.v-sub {
  font-family: 'Arial Rounded MT Bold', 'Bahnschrift', 'Segoe UI', sans-serif;
  font-weight: 900;
  font-size: 32px;
  letter-spacing: 0.08em;
  color: #FFFFFF;
  line-height: 1;
  margin-left: 2px;
}
.v-pill {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-family: 'Arial Rounded MT Bold', 'Segoe UI Black', sans-serif;
  font-weight: 900;
  font-size: 34px;
  letter-spacing: 0.06em;
  color: #FFFFFF;
  line-height: 1;
  padding: 6px 14px;
  border-radius: 12px;
  border: 6px solid #FFFFFF;
}
"""


def render_vertigo_html(badge: dict) -> str:
    bid = badge["id"]
    grp = badge["group"]
    lbl = badge["label"]
    sub = badge.get("sub", "")
    col_a, col_b, core = GROUP_PALETTES.get(grp, ("#FF1A75", "#00E5FF", "#FFFFFF"))

    # Fine-tune font size & vertigo offset ratio (~50% of stroke width = iconic Image 1 split!)
    is_cjk = has_cjk(lbl)
    if is_cjk:
        fs = 68 if len(lbl) <= 4 else 60
        dx, dy = 1.5, 4.3
    else:
        n = len(lbl)
        if n <= 3:
            fs = 88
            dx, dy = 2.2, 6.6
        elif n <= 6:
            fs = 78
            dx, dy = 2.0, 6.0
        elif n <= 10:
            fs = 68
            dx, dy = 1.8, 5.4
        else:
            fs = 60
            dx, dy = 1.6, 4.8

    # Special signature layouts for iconic badges (clean frameless sub-labels = zero border clutter!)
    icon_svg = _vertigo_icon_paths(badge)
    if bid in ("res-8k", "res-4k", "res-2k", "ed-imax", "ed-imax-e", "sp-netflix", "sp-viutv", "sp-tvb", "sp-hulu", "sp-mubi"):
        if bid == "sp-netflix":
            icon_svg = ""
            lbl_html = '<span class="v-txt" style="font-size:78px;letter-spacing:0.06em;">NETFLIX</span>'
        elif bid == "res-4k":
            icon_svg = ""
            lbl_html = '<span class="v-txt" style="font-size:94px;letter-spacing:-0.01em;">4K</span><span class="v-sub" style="font-size:38px;opacity:0.95;">UHD</span>'
        elif bid == "res-8k":
            icon_svg = ""
            lbl_html = '<span class="v-txt" style="font-size:94px;letter-spacing:-0.01em;">8K</span><span class="v-sub" style="font-size:38px;opacity:0.95;">UHD</span>'
        elif bid == "res-2k":
            icon_svg = ""
            lbl_html = '<span class="v-txt" style="font-size:90px;">2K</span><span class="v-sub" style="font-size:36px;opacity:0.95;">QHD</span>'
        elif bid == "sp-viutv":
            icon_svg = ""
            lbl_html = '<span class="v-txt" style="font-size:84px;letter-spacing:-0.02em;">viu</span><span class="v-txt" style="font-size:72px;letter-spacing:0.03em;margin-left:4px;">TV</span>'
        elif bid == "ed-imax-e":
            icon_svg = ""
            lbl_html = '<span class="v-txt" style="font-size:78px;letter-spacing:0.12em;">IMAX</span><span class="v-sub" style="font-size:30px;">ENHANCED</span>'
        elif bid == "ed-imax":
            icon_svg = ""
            lbl_html = '<span class="v-txt" style="font-size:86px;letter-spacing:0.16em;">IMAX</span>'
        else:
            icon_svg = ""
            lbl_html = f'<span class="v-txt" style="font-size:{fs}px;">{html_lib.escape(lbl)}</span>'
    else:
        cls = "v-cjk" if is_cjk else "v-txt"
        sub_html = ""
        if sub and len(sub) <= 5 and not has_cjk(sub) and grp in ("gr", "gsfmt", "gsub", "gsubm", "greg", "gqual"):
            sub_html = f'<span class="v-sub">{html_lib.escape(sub)}</span>'
        elif sub and has_cjk(sub) and len(sub) <= 2 and grp in ("gs", "greg"):
            sub_html = f'<span class="v-sub v-cjk" style="font-size:34px;letter-spacing:0.06em;">{html_lib.escape(sub)}</span>'
        lbl_html = f'<span class="{cls}" style="font-size:{fs}px;">{html_lib.escape(lbl)}</span>{sub_html}'

    uid = bid.replace("-", "_")
    fsvg = build_vertigo_filter_svg(uid, col_a, col_b, core, dx=dx, dy=dy)
    return f"""{fsvg}<div class="v-wrap" id="badge">
      <div class="v-inner" style="filter:url(#vf_{uid});">
        {icon_svg}{lbl_html}
      </div>
    </div>"""


def tight_normalize_png(png_path: Path, target_h: int = TARGET_H, pad_y: int = 4, pad_x: int = 8) -> int:
    im = Image.open(png_path).convert("RGBA")
    alpha = im.split()[3]
    mask = alpha.point(lambda a: 255 if a > 20 else 0)
    bbox = mask.getbbox()
    if not bbox:
        return im.width
    x0 = max(0, bbox[0] - 3)
    y0 = max(0, bbox[1] - 3)
    x1 = min(im.width, bbox[2] + 3)
    y1 = min(im.height, bbox[3] + 3)
    cropped = im.crop((x0, y0, x1, y1))

    inner_h = target_h - pad_y * 2
    scale = inner_h / cropped.height
    max_aspect = 4.6
    new_w = int(round(cropped.width * scale))
    new_h = inner_h
    if new_w / target_h > max_aspect:
        scale2 = (max_aspect * target_h) / cropped.width
        new_w = int(round(cropped.width * scale2))
        new_h = int(round(cropped.height * scale2))

    resized = cropped.resize((max(1, new_w), max(1, new_h)), Image.LANCZOS)
    canvas = Image.new("RGBA", (new_w + pad_x * 2, target_h), (0, 0, 0, 0))
    canvas.paste(resized, (pad_x, (target_h - new_h) // 2), resized)
    canvas.save(png_path, optimize=True)
    return canvas.width


def render_vertigo_pack(only_ids=None, out_dir: Path = None):
    png_dir = out_dir or (ROOT / "assets" / "png" / "vertigo-neon")
    png_dir.mkdir(parents=True, exist_ok=True)
    targets = [b for b in BADGES if (not only_ids or b["id"] in only_ids)]

    dim_path = ROOT / "assets" / "dimensions.json"
    dims = json.loads(dim_path.read_text(encoding="utf-8")) if dim_path.exists() else {}
    widths = dims.get("vertigo-neon", {}) if only_ids else {}

    with sync_playwright() as p:
        exe_candidates = [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        ]
        exe = next((x for x in exe_candidates if os.path.exists(x)), None)
        browser = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
        page = browser.new_page(viewport={"width": 1600, "height": CANVAS_H}, device_scale_factor=2)
        page.set_content(f"<!doctype html><html><head><meta charset='utf-8'><style>{BASE_CSS}</style></head><body><div id='mount'></div></body></html>")

        for b in targets:
            snippet = render_vertigo_html(b)
            page.evaluate("(html) => { document.getElementById('mount').innerHTML = html; }", snippet)
            el = page.locator("#badge")
            out_path = png_dir / f"{b['id']}.png"
            el.screenshot(path=str(out_path), omit_background=True)
            widths[b["id"]] = tight_normalize_png(out_path)

        browser.close()

    if not out_dir:
        dims["vertigo-neon"] = widths
        dim_path.write_text(json.dumps(dims, indent=2), encoding="utf-8")
    print(f"Done vertigo-neon: {len(targets)} full-bleed 128px chromatic vertigo PNG badges!")


if __name__ == "__main__":
    render_vertigo_pack()
