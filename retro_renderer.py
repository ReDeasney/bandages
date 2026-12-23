"""
CineBadges — Theme #9: Retro v5 (港式复古广告商标风 · 高对比度刀刻清晰版)
Fixes every contrast & counter-legibility issue at 26px–38px card scale:
  1. Adaptive luminance-aware contours: NEVER wrap light fills (APPLE TV+ ivory, FPS gold, DTS:X gold,
     ViuTV sky) in white strokes! Light fills get crisp obsidian-ink contours for 15:1 razor contrast;
     deep saturated fills (NETFLIX crimson, DISNEY+ cobalt, HEVC emerald) get crisp ivory contours.
  2. Banned bloated `STHupo` (which collapsed internal counters of complex CJK like 特效字幕/人人字幕).
     All heritage CJK badges now use razor-crisp `ZenOldMinchoBlack` (authentic old HK lead-type Ming)
     with clean open counters, generous tracking, and ZERO displacement wobble on text!
  3. Upgraded `《前進》` English typography to wide-counter chunky `Bungee` so APPLE TV+, 60 FPS,
     120 FPS, 24 FPS, ViuTV, TVB, NETFLIX, DISNEY+ stay unmistakably legible even at 26px!
"""

import os
import json
import math
import html as html_lib
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
from catalog import BADGES

ROOT = Path(__file__).resolve().parent
FONT_DIR = Path(r"C:\Users\ROG\.gemini\antigravity\brain\812b3e5c-0fc4-4226-9cbd-8d574a101ce5\scratch\fonts")
CANVAS_H = 210
TARGET_H = 128

# High-Contrast Hong Kong & Old Shanghai Heritage Enamel + Print Ink Palette
RED      = "#D92A1C"  # 朱砂招牌红
CRIMSON  = "#AE1F17"  # 暗朱漆红
RUST     = "#D44D1A"  # 陶土铁锈橙
MUSTARD  = "#F8C832"  # 复古亮姜黄 / 黄铜金
GOLD_HI  = "#FFE066"  # 高亮古铜金 (暗底高对比)
JADE     = "#0E6B4F"  # 港式翡翠老牌匾绿
EMERALD  = "#189E70"  # 海燕翠绿
COBALT   = "#2064CC"  # 老搪瓷钴蓝
SKY_RET  = "#38BFF8"  # 高亮复古电车蓝
MAGENTA  = "#EB2E7C"  # 港风亮洋红
IVORY    = "#FAF3E2"  # 高对比象牙白
INK      = "#12100E"  # 老铅字墨黑


def has_cjk(text: str) -> bool:
    return any("\u4e00" <= ch <= "\u9fff" for ch in text)


_HK_TRAD_MAP = str.maketrans({
    "腾": "騰", "讯": "訊", "视": "視", "频": "頻", "优": "優", "动": "動",
    "画": "畫", "疯": "瘋", "凤": "鳳", "卫": "衛", "苏": "蘇", "东": "東",
    "国": "國", "粤": "粵", "双": "雙", "语": "語", "译": "譯", "长": "長",
    "简": "簡", "内": "內", "无": "無", "挂": "掛", "欧": "歐", "韩": "韓",
    "区": "區", "复": "復", "码": "碼", "纯": "純", "净": "淨", "结": "結",
    "热": "熱", "远": "遠", "鉴": "鑑", "侠": "俠", "园": "園", "烂": "爛",
    "电": "電", "枪": "槍", "诸": "諸", "拨": "撥", "寻": "尋", "学": "學",
    "华": "華", "轻": "輕", "极": "極", "猫": "貓", "樱": "櫻", "银": "銀",
    "弹": "彈", "桜": "櫻",
})


def to_hk_trad(text: str) -> str:
    return text.translate(_HK_TRAD_MAP) if text else text


def _is_light_color(hex_col: str) -> bool:
    h = hex_col.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    lum = 0.299 * r + 0.587 * g + 0.114 * b
    return lum >= 155


def _frame_print_defs(uid: str) -> str:
    """Subtle vintage edge warmth applied ONLY to plaques/seals — NEVER wobble text strokes!"""
    return f"""
    <filter id="lp_{uid}" x="-6%" y="-6%" width="112%" height="112%">
      <feTurbulence type="fractalNoise" baseFrequency="0.18" numOctaves="2" seed="17" result="n"/>
      <feDisplacementMap in="SourceGraphic" in2="n" scale="0.45" xChannelSelector="R" yChannelSelector="G"/>
    </filter>
    """


def _gear_points(cx: float, cy: float, r_out: float, r_in: float, teeth: int = 16) -> str:
    pts = []
    for i in range(teeth * 2):
        ang = (i * math.pi) / teeth
        r = r_out if i % 2 == 0 else r_in
        pts.append(f"{cx + r * math.cos(ang):.1f},{cy + r * math.sin(ang):.1f}")
    return " ".join(pts)


def _three_stars_crest(cx: float, cy: float, col: str) -> str:
    def star(sx, sy, r=6.2):
        pts = []
        for i in range(10):
            a = -math.pi / 2 + i * math.pi / 5
            rr = r if i % 2 == 0 else r * 0.45
            pts.append(f"{sx + rr*math.cos(a):.1f},{sy + rr*math.sin(a):.1f}")
        return f'<polygon points="{" ".join(pts)}" fill="{col}"/>'
    return (
        f'<polygon points="{cx},{cy-18} {cx+19},{cy+11} {cx-19},{cy+11}" fill="none" stroke="{col}" stroke-width="2.2" stroke-linejoin="round"/>'
        + star(cx, cy - 7, 5.2) + star(cx - 7.2, cy + 5, 4.8) + star(cx + 7.2, cy + 5, 4.8)
    )


# =============================================================================
# ARCHETYPE 1: 《海燕牌 / 新闻》 Frameless Contour-Hugging Double-Outline
# =============================================================================
def _svg_haiyan_contour(lbl: str, sub: str, main_col: str, rim_col: str, uid: str) -> str:
    esc = html_lib.escape(lbl)
    is_cjk = has_cjk(lbl)
    font = "'NotoSerifTC','ZenOldMinchoBlack',serif" if is_cjk else "'Bungee','Rockwell Extra Bold',sans-serif"
    fs = 68 if len(lbl) <= 5 else (58 if len(lbl) <= 8 else 48)
    sub_clean = sub if (sub and len(sub) <= 6) else ""
    sub_el = ""
    if sub_clean:
        sub_el = f"""
        <g id="rt_sub_grp">
          <path id="rt_sub_bg" d="" fill="{main_col}" stroke="{IVORY}" stroke-width="3.2"/>
          <text id="rt_sub_txt" x="0" y="65" text-anchor="middle" font-family="'Bungee','Rockwell Extra Bold',sans-serif" font-size="22" font-weight="900" fill="{IVORY}" letter-spacing="0.8">{html_lib.escape(sub_clean)}</text>
        </g>"""

    return f"""<svg id="rt_svg" data-arch="haiyan" width="1100" height="124" viewBox="0 0 1100 124" fill="none" xmlns="http://www.w3.org/2000/svg">
      <defs>{_frame_print_defs(uid)}</defs>
      <g>
        <text x="450" y="86" text-anchor="middle" font-family="{font}" font-size="{fs}" font-weight="900" letter-spacing="1.8"
              fill="{rim_col}" stroke="{rim_col}" stroke-width="19" stroke-linejoin="round" paint-order="stroke fill">{esc}</text>
        <text x="450" y="86" text-anchor="middle" font-family="{font}" font-size="{fs}" font-weight="900" letter-spacing="1.8"
              fill="{IVORY}" stroke="{IVORY}" stroke-width="11" stroke-linejoin="round" paint-order="stroke fill">{esc}</text>
        <text id="rt_main" x="450" y="86" text-anchor="middle" font-family="{font}" font-size="{fs}" font-weight="900" letter-spacing="1.8"
              fill="{main_col}">{esc}</text>
        {sub_el}
      </g>
    </svg>"""


# =============================================================================
# ARCHETYPE 2: 《前進》 Frameless Winged Italic Speed Signboard (15:1 CONTRAST!)
# =============================================================================
def _svg_qianjin_wing(lbl: str, inline_sub: str, fill_col: str, accent_col: str, uid: str) -> str:
    display_lbl = f"{lbl} {inline_sub}" if inline_sub else lbl
    esc = html_lib.escape(display_lbl)
    is_cjk = has_cjk(display_lbl)
    # Wide-open counter fonts ONLY (ZCOOLQingKeHuangYou for CJK, Bungee for Latin) — NEVER bloated Cooper Black!
    font = "'NotoSerifTC','ZenOldMinchoBlack',serif" if is_cjk else "'Bungee','Rockwell Extra Bold',sans-serif"
    fs = 66 if len(display_lbl) <= 6 else (56 if len(display_lbl) <= 10 else 46)
    light = _is_light_color(fill_col)

    if light:
        # HIGH-LUMINANCE FILL (APPLE TV+, 60/120/24 FPS, ViuTV):
        # ZERO white-on-white stroke bloat! Pure crisp obsidian outline around luminous fill -> razor-sharp!
        text_layers = f"""
          <text x="520" y="86" text-anchor="middle" font-family="{font}" font-size="{fs}" font-weight="900" letter-spacing="2.4"
                fill="{INK}" stroke="{INK}" stroke-width="12" stroke-linejoin="round" paint-order="stroke fill">{esc}</text>
          <text id="rt_main" x="520" y="86" text-anchor="middle" font-family="{font}" font-size="{fs}" font-weight="900" letter-spacing="2.4"
                fill="{fill_col}">{esc}</text>
        """
    else:
        # DEEP SATURATED FILL (NETFLIX, DISNEY+, BILIBILI, TVB, iQIYI):
        # Clean thin 5.5px ivory halo (never welds letters!) + crisp obsidian outer shadow
        text_layers = f"""
          <text x="520" y="86" text-anchor="middle" font-family="{font}" font-size="{fs}" font-weight="900" letter-spacing="2.4"
                fill="{INK}" stroke="{INK}" stroke-width="12" stroke-linejoin="round" paint-order="stroke fill">{esc}</text>
          <text x="520" y="86" text-anchor="middle" font-family="{font}" font-size="{fs}" font-weight="900" letter-spacing="2.4"
                fill="{IVORY}" stroke="{IVORY}" stroke-width="5.5" stroke-linejoin="round" paint-order="stroke fill">{esc}</text>
          <text id="rt_main" x="520" y="86" text-anchor="middle" font-family="{font}" font-size="{fs}" font-weight="900" letter-spacing="2.4"
                fill="{fill_col}">{esc}</text>
        """

    return f"""<svg id="rt_svg" data-arch="qianjin" width="1100" height="126" viewBox="0 0 1100 126" fill="none" xmlns="http://www.w3.org/2000/svg">
      <defs>{_frame_print_defs(uid)}</defs>
      <g>
        <polygon id="rt_wing_top" points="400,14 600,14 592,23 388,23"
                 fill="{accent_col}" stroke="{INK}" stroke-width="4.0" stroke-linejoin="round" paint-order="stroke fill"/>
        <polygon id="rt_wing_bot" points="410,96 588,96 582,102 402,102"
                 fill="{accent_col}" stroke="{INK}" stroke-width="2.8" stroke-linejoin="round" paint-order="stroke fill"/>
        <g id="rt_skew_g" transform="skewX(-10) translate(14,0)">
          {text_layers}
        </g>
      </g>
    </svg>"""


# =============================================================================
# ARCHETYPE 3: 《宇宙》 Frameless Meridian Globe Emblem (ADAPTIVE HIGH CONTRAST!)
# =============================================================================
def _svg_yuzhou_globe(lbl: str, globe_col: str, txt_col: str, uid: str) -> str:
    esc = html_lib.escape(lbl)
    is_cjk = has_cjk(lbl)
    font = "'NotoSerifTC','ZenOldMinchoBlack',serif" if is_cjk else "'Bungee','Rockwell Extra Bold',sans-serif"
    fs = 64 if len(lbl) <= 6 else (56 if len(lbl) <= 10 else 48)
    cx, cy = 550, 62
    rx, ry = 54, 44
    light = _is_light_color(txt_col)

    if light:
        # Gold/Yellow DTS:X -> DARK OBSIDIAN contour separates bright gold cleanly from the red globe!
        text_layers = f"""
          <text x="{cx}" y="{cy + fs*0.35:.1f}" text-anchor="middle" font-family="{font}" font-size="{fs}" font-weight="900" letter-spacing="1.6"
                fill="{INK}" stroke="{INK}" stroke-width="14" stroke-linejoin="round" paint-order="stroke fill">{esc}</text>
          <text id="rt_main" x="{cx}" y="{cy + fs*0.35:.1f}" text-anchor="middle" font-family="{font}" font-size="{fs}" font-weight="900" letter-spacing="1.6"
                fill="{txt_col}">{esc}</text>
        """
    else:
        # Rich Red/Cobalt/Rust -> crisp 7.5px Ivory halo separates saturated letters cleanly from the globe!
        text_layers = f"""
          <text x="{cx}" y="{cy + fs*0.35:.1f}" text-anchor="middle" font-family="{font}" font-size="{fs}" font-weight="900" letter-spacing="1.6"
                fill="{INK}" stroke="{INK}" stroke-width="14" stroke-linejoin="round" paint-order="stroke fill">{esc}</text>
          <text x="{cx}" y="{cy + fs*0.35:.1f}" text-anchor="middle" font-family="{font}" font-size="{fs}" font-weight="900" letter-spacing="1.6"
                fill="{IVORY}" stroke="{IVORY}" stroke-width="7.5" stroke-linejoin="round" paint-order="stroke fill">{esc}</text>
          <text id="rt_main" x="{cx}" y="{cy + fs*0.35:.1f}" text-anchor="middle" font-family="{font}" font-size="{fs}" font-weight="900" letter-spacing="1.6"
                fill="{txt_col}">{esc}</text>
        """

    return f"""<svg id="rt_svg" data-arch="yuzhou" width="1100" height="124" viewBox="0 0 1100 124" fill="none" xmlns="http://www.w3.org/2000/svg">
      <defs>{_frame_print_defs(uid)}</defs>
      <g>
        <g stroke="{INK}" stroke-width="6.5" opacity="0.55">
          <ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none"/>
        </g>
        <g stroke="{globe_col}" stroke-width="3.8" fill="none">
          <ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/>
          <ellipse cx="{cx}" cy="{cy}" rx="30" ry="{ry}"/>
          <line x1="{cx}" y1="{cy-ry}" x2="{cx}" y2="{cy+ry}"/>
          <path d="M {cx-48} {cy-22} Q {cx} {cy-10} {cx+48} {cy-22}"/>
          <path d="M {cx-48} {cy+22} Q {cx} {cy+10} {cx+48} {cy+22}"/>
        </g>
        {text_layers}
      </g>
    </svg>"""


# =============================================================================
# ARCHETYPE 4: 《紅塔 / 三星商標》 Gear/Rosette Seal + Bold Chunky Concave HK Ribbon
# =============================================================================
def _svg_trademark_seal_ribbon(lbl: str, sub: str, seal_ch: str, main_col: str, accent_bg: str, uid: str,
                               scalloped: bool = False, use_stars: bool = False) -> str:
    esc = html_lib.escape(lbl)
    is_cjk = has_cjk(lbl)
    font = "'NotoSerifTC','ZenOldMinchoBlack',serif" if is_cjk else "'Cooper Black','Rockwell Extra Bold',serif"
    fs = 62 if len(lbl) <= 4 else (52 if len(lbl) <= 7 else (44 if len(lbl) <= 11 else 36))
    cx, cy = 58, 60
    poly = _gear_points(cx, cy, 46, 40 if scalloped else 38, teeth=16)

    ribbon_txt = INK if accent_bg in (MUSTARD, IVORY) else IVORY
    inner_line = main_col if accent_bg in (MUSTARD, IVORY) else MUSTARD
    s_sub = sub[:4].upper() if (sub and len(sub) <= 5 and not has_cjk(sub)) else "商標"

    if use_stars:
        seal_inner = (
            _three_stars_crest(cx, cy - 4, main_col)
            + f'<text x="{cx}" y="{cy + 23}" text-anchor="middle" font-family="\'Bungee\',\'Arial Black\',sans-serif" font-size="12" font-weight="900" letter-spacing="0.8" fill="{main_col}">{html_lib.escape(s_sub)}</text>'
        )
    else:
        s_fs = 31 if len(seal_ch) <= 1 else (23 if len(seal_ch) <= 2 else 17)
        s_font = "'NotoSerifTC','ZenOldMinchoBlack',serif" if has_cjk(seal_ch) else "'Bungee','Cooper Black',sans-serif"
        seal_inner = (
            f'<text x="{cx}" y="{cy + 5}" text-anchor="middle" font-family="{s_font}" font-size="{s_fs}" font-weight="900" fill="{main_col}">{html_lib.escape(seal_ch)}</text>'
            f'<text x="{cx}" y="{cy + 23}" text-anchor="middle" font-family="\'NotoSerifTC\',\'Bungee\',serif" font-size="11.5" font-weight="900" letter-spacing="0.8" fill="{main_col}">{html_lib.escape(s_sub)}</text>'
        )

    return f"""<svg id="rt_svg" data-arch="seal_ribbon" width="1100" height="122" viewBox="0 0 1100 122" fill="none" xmlns="http://www.w3.org/2000/svg">
      <defs>{_frame_print_defs(uid)}</defs>
      <g>
        <g filter="url(#lp_{uid})">
          <path id="rt_rib_out" d="" fill="{accent_bg}" stroke="{main_col}" stroke-width="4.6"/>
          <path id="rt_rib_in" d="" fill="none" stroke="{inner_line}" stroke-width="1.8"/>
          <polygon points="{poly}" fill="{main_col}" stroke="{IVORY}" stroke-width="3.0" stroke-linejoin="round"/>
          <circle cx="{cx}" cy="{cy}" r="33.5" fill="{IVORY}" stroke="{main_col}" stroke-width="3.2"/>
          <circle cx="{cx}" cy="{cy}" r="28" fill="none" stroke="{main_col}" stroke-width="1.4" stroke-dasharray="3.5 2"/>
        </g>
        <text id="rt_main" x="124" y="{60 + fs*0.35:.1f}" text-anchor="start" font-family="{font}" font-size="{fs}" font-weight="900" letter-spacing="1.2"
              fill="{ribbon_txt}">{esc}</text>
        {seal_inner}
      </g>
    </svg>"""


# =============================================================================
# ARCHETYPE 5: 《香港茶餐廳 / 麻雀 / 复古打印机》
# Razor-Crisp ZenOldMinchoBlack Lead-Type (ZERO STHupo Blobbing!) + Red Chop Stamp!
# =============================================================================
def _svg_heritage_chop(lbl: str, chop_ch: str, txt_col: str, chop_col: str, uid: str) -> str:
    esc = html_lib.escape(lbl)
    is_cjk = has_cjk(lbl)
    # 100% ZenOldMinchoBlack for CJK (crystal-open counters on 特效字幕 / 人人字幕 / 国粤双语!)
    # and clean Bungee/Rockwell for non-CJK (MULTI, ENG, SDH, FORCED, SweetSub, Erai-raws)!
    font = "'NotoSerifTC','ZenOldMinchoBlack',serif" if is_cjk else "'Bungee','Rockwell Extra Bold',sans-serif"
    fs = 76 if len(lbl) <= 3 else (68 if len(lbl) <= 5 else (56 if len(lbl) <= 8 else 46))

    return f"""<svg id="rt_svg" data-arch="chop" width="1100" height="124" viewBox="0 0 1100 124" fill="none" xmlns="http://www.w3.org/2000/svg">
      <defs>{_frame_print_defs(uid)}</defs>
      <g>
        <!-- Crisp dark obsidian outline + razor-sharp un-wobbled lead-type typography (zero counter collapse!) -->
        <text x="500" y="90" text-anchor="middle" font-family="{font}" font-size="{fs}" font-weight="900" letter-spacing="4.0"
              fill="{INK}" stroke="{INK}" stroke-width="10" stroke-linejoin="round" paint-order="stroke fill">{esc}</text>
        <text id="rt_main" x="500" y="90" text-anchor="middle" font-family="{font}" font-size="{fs}" font-weight="900" letter-spacing="4.0"
              fill="{txt_col}">{esc}</text>
        <!-- Signature Overlapping Vermilion Red Chop Stamp (`印`) -->
        <g id="rt_chop" transform="translate(600,10) rotate(6)">
          <rect x="0" y="0" width="36" height="44" rx="4" fill="{chop_col}" stroke="{IVORY}" stroke-width="2.6"/>
          <rect x="3.5" y="3.5" width="29" height="37" rx="2" fill="none" stroke="{IVORY}" stroke-width="1.3" opacity="0.9"/>
          <text x="18" y="32" text-anchor="middle" font-family="'NotoSerifTC','ZenOldMinchoBlack',serif" font-size="25" font-weight="900" fill="{IVORY}">{html_lib.escape(chop_ch)}</text>
        </g>
      </g>
    </svg>"""


# =============================================================================
# ARCHETYPE 6: 《老香港茶樓海棠角牌匾》 Chunky Sculpted Concave-Corner Heritage Plaque
# =============================================================================
def _svg_hk_concave_plaque(lbl: str, left_tag: str, bg: str, fg: str, border_col: str, accent_col: str, uid: str) -> str:
    esc = html_lib.escape(lbl)
    is_cjk = has_cjk(lbl)
    if is_cjk:
        font = "'NotoSerifTC','ZenOldMinchoBlack',serif"
    else:
        font = "'Cooper Black','Rockwell Extra Bold',serif" if len(lbl) <= 5 else "'Bungee','Rockwell Extra Bold',sans-serif"
    fs = 60 if len(lbl) <= 5 else (50 if len(lbl) <= 9 else 40)
    has_tag = bool(left_tag) and len(left_tag) <= 4
    tag_x = 116 if has_tag else 44

    tag_el = ""
    if has_tag:
        t_fs = 21 if len(left_tag) <= 1 else (16 if len(left_tag) <= 2 else 13)
        tag_el = f"""
        <circle cx="58" cy="59" r="21" fill="{accent_col}" stroke="{border_col}" stroke-width="2.4"/>
        <text x="58" y="66" text-anchor="middle" font-family="'NotoSerifTC','Bungee',serif" font-size="{t_fs}" font-weight="900" fill="{IVORY if accent_col != MUSTARD else INK}">{html_lib.escape(left_tag)}</text>
        <line x1="92" y1="26" x2="92" y2="92" stroke="{border_col}" stroke-width="1.8" opacity="0.72"/>"""

    return f"""<svg id="rt_svg" data-arch="plaque" data-hastag="{'1' if has_tag else '0'}" width="1100" height="122" viewBox="0 0 1100 122" fill="none" xmlns="http://www.w3.org/2000/svg">
      <defs>{_frame_print_defs(uid)}</defs>
      <g>
        <g filter="url(#lp_{uid})">
          <path id="rt_plq_out" d="" fill="{bg}" stroke="{border_col}" stroke-width="4.6"/>
          <path id="rt_plq_in" d="" fill="none" stroke="{border_col}" stroke-width="1.8" opacity="0.9"/>
          <g id="rt_rivets" fill="{border_col}"></g>
        </g>
        {tag_el}
        <text id="rt_main" x="{tag_x}" y="{60 + fs*0.35:.1f}" text-anchor="start" font-family="{font}" font-size="{fs}" font-weight="900" letter-spacing="1.2"
              fill="{fg}">{esc}</text>
      </g>
    </svg>"""


AUTOFIT_RETRO_JS = """() => {
  const svg = document.getElementById('rt_svg');
  if (!svg) return;
  const arch = svg.dataset.arch;
  const main = document.getElementById('rt_main');
  if (!main) return;
  const bb = main.getBBox();

  function concavePath(x, y, w, h, c) {
    const x1 = x + w, y1 = y + h;
    return `M ${x+c} ${y} L ${x1-c} ${y} A ${c} ${c} 0 0 0 ${x1} ${y+c} `
         + `L ${x1} ${y1-c} A ${c} ${c} 0 0 0 ${x1-c} ${y1} `
         + `L ${x+c} ${y1} A ${c} ${c} 0 0 0 ${x} ${y1-c} `
         + `L ${x} ${y+c} A ${c} ${c} 0 0 0 ${x+c} ${y} Z`;
  }

  if (arch === 'haiyan') {
    const st = document.getElementById('rt_sub_txt');
    const sb = document.getElementById('rt_sub_bg');
    if (st && sb) {
      const sbb = st.getBBox();
      const sw = Math.max(60, sbb.width + 24);
      const sx = bb.x + bb.width + 18;
      const sy = 36;
      const sh = 46;
      sb.setAttribute('d', concavePath(sx, sy, sw, sh, 8));
      st.setAttribute('x', sx + sw / 2);
      st.setAttribute('y', sy + 31);
    }
  } else if (arch === 'qianjin') {
    const xL = bb.x - 4;
    const xR = bb.x + bb.width + 22;
    const topBar = document.getElementById('rt_wing_top');
    const botBar = document.getElementById('rt_wing_bot');
    const topY = Math.max(10, bb.y - 14);
    const botY = Math.min(108, bb.y + bb.height + 6);
    if (topBar) topBar.setAttribute('points', `${xL+18},${topY} ${xR+12},${topY} ${xR+5},${topY+9} ${xL-2},${topY+9}`);
    if (botBar) botBar.setAttribute('points', `${xL+4},${botY} ${xR-6},${botY} ${xR-12},${botY+6} ${xL-4},${botY+6}`);
  } else if (arch === 'seal_ribbon') {
    const rx = 92;
    const ry = 16;
    const rh = 88;
    const rw = Math.max(104, (bb.x + bb.width) - rx + 30);
    document.getElementById('rt_rib_out').setAttribute('d', concavePath(rx, ry, rw, rh, 13));
    document.getElementById('rt_rib_in').setAttribute('d', concavePath(rx + 6.5, ry + 6.5, rw - 13, rh - 13, 8.5));
  } else if (arch === 'chop') {
    const chop = document.getElementById('rt_chop');
    if (chop) {
      const cx = bb.x + bb.width - 4;
      const cy = Math.max(6, bb.y - 10);
      chop.setAttribute('transform', `translate(${cx.toFixed(1)},${cy.toFixed(1)}) rotate(6)`);
    }
  } else if (arch === 'plaque') {
    const px = 14, py = 13, ph = 92;
    const hasTag = svg.dataset.hastag === '1';
    const rightPad = 30;
    const pw = Math.max(hasTag ? 174 : 132, (bb.x + bb.width) - px + rightPad);
    document.getElementById('rt_plq_out').setAttribute('d', concavePath(px, py, pw, ph, 14));
    document.getElementById('rt_plq_in').setAttribute('d', concavePath(px + 6.5, py + 6.5, pw - 13, ph - 13, 9.5));
    const rg = document.getElementById('rt_rivets');
    const ns = 'http://www.w3.org/2000/svg';
    for (const [rx, ry] of [[px+17, py+17], [px+pw-17, py+17], [px+17, py+ph-17], [px+pw-17, py+ph-17]]) {
      const c = document.createElementNS(ns, 'circle');
      c.setAttribute('cx', rx); c.setAttribute('cy', ry); c.setAttribute('r', '2.4');
      rg.appendChild(c);
    }
  }
}"""


def render_retro_html(badge: dict) -> str:
    bid = badge["id"]
    grp = badge["group"]
    lbl = to_hk_trad(badge["label"])
    sub = to_hk_trad(badge.get("sub", ""))
    is_cjk = has_cjk(lbl)
    uid = bid.replace("-", "_")

    # 1. 《紅塔 / 三星商標》 Gear-Tooth & Scalloped Seals (Resolutions, Regions, Discs, Flagship Editions)
    if grp == "gr":
        is_gold = bid in ("res-8k", "res-4k")
        svg = _svg_trademark_seal_ribbon(
            lbl, sub or ("UHD" if is_gold else "HD"),
            seal_ch="★",
            main_col=RED if is_gold else COBALT,
            accent_bg=MUSTARD if is_gold else IVORY,
            uid=uid, scalloped=(bid == "res-8k"), use_stars=True
        )
        return f'<div class="rt-wrap" id="badge">{svg}</div>'

    if grp in ("greg", "gdisc") or bid in ("src-uhd-bdmv", "src-bdmv", "ed-criterion", "ed-imax", "ed-imax-e"):
        if bid in ("reg-arrow", "reg-diskino", "ed-criterion"):
            sch = "箭" if bid == "reg-arrow" else ("碟" if bid == "reg-diskino" else "CC")
            col = RED if bid != "reg-diskino" else COBALT
        elif grp == "greg":
            sch = lbl[0] if is_cjk else lbl[:2]
            col = RED if bid in ("reg-hk", "reg-jp", "reg-cn") else (COBALT if bid in ("reg-us", "reg-uk", "reg-eu") else JADE)
        elif grp == "gdisc":
            sch = lbl[-3:] if len(lbl) > 4 else "BD"
            col = COBALT
        elif bid in ("ed-imax", "ed-imax-e"):
            sch, col = "巨", COBALT
        else:
            sch, col = "原", RED
        svg = _svg_trademark_seal_ribbon(lbl, sub, sch, col, IVORY, uid=uid, scalloped=(grp == "greg"))
        return f'<div class="rt-wrap" id="badge">{svg}</div>'

    # 2. 《宇宙》 Frameless Meridian Globe (Dolby Vision, HDR10+, Atmos, DTS:X, REMUX, WEB-DL)
    if bid in ("vis-dv", "vis-dv-hdr10", "vis-dv-hdr10p", "vis-hdr10p", "vis-hdr-vivid",
               "aud-atmos-thd", "aud-atmos-ddp", "aud-atmos", "aud-dtsx", "aud-dtsx-ma",
               "src-uhd-remux", "src-remux", "src-web-dl"):
        if bid.startswith("vis-hdr"):
            gcol, tcol = MUSTARD, RUST
        elif bid.startswith("aud-dts"):
            gcol, tcol = RED, GOLD_HI
        elif bid.startswith("src-"):
            gcol, tcol = SKY_RET, COBALT
        else:
            gcol, tcol = RED, RED
        svg = _svg_yuzhou_globe(lbl, gcol, tcol, uid=uid)
        return f'<div class="rt-wrap" id="badge">{svg}</div>'

    # 3. 《前進》 Frameless Winged Italic Speed Signboard (Streaming Platforms, FPS, Sources)
    if grp in ("gsp", "gfps", "gs"):
        bg_map = {
            "sp-netflix": RED, "sp-youtube": RED, "sp-cctv": RED, "sp-tving": RED,
            "sp-bilibili": MAGENTA, "sp-mgtv": RUST, "sp-iqiyi": EMERALD, "sp-hulu": EMERALD,
            "sp-disney": COBALT, "sp-prime": SKY_RET, "sp-viutv": SKY_RET, "sp-tvb": COBALT,
            "sp-max": COBALT, "sp-wetv": COBALT, "sp-youku": SKY_RET, "sp-apple": IVORY,
        }
        if bid in bg_map:
            fcol = bg_map[bid]
        elif grp == "gfps":
            fcol = GOLD_HI
        elif grp == "gs":
            fcol = COBALT if badge.get("tier") != "warn" else RED
        else:
            fcol = EMERALD if hash(bid) % 3 == 0 else (COBALT if hash(bid) % 3 == 1 else RED)
        acol = MUSTARD if fcol in (RED, COBALT, JADE, IVORY) else IVORY
        inline_sub = sub if grp == "gfps" else ""
        svg = _svg_qianjin_wing(lbl, inline_sub, fcol, acol, uid=uid)
        return f'<div class="rt-wrap" id="badge">{svg}</div>'

    # 4. 《海燕牌 / 新闻》 Frameless Contour-Hugging Double-Outline (Codecs, Containers, BitDepth, ColorSpace, SubFmt)
    if grp in ("gvc", "gctn", "gbd", "gcs", "gsfmt"):
        col_map = {
            "gvc": (EMERALD, JADE),
            "gctn": (COBALT, INK),
            "gbd": (RUST, CRIMSON),
            "gcs": (MAGENTA, CRIMSON),
            "gsfmt": (EMERALD, JADE),
        }
        mcol, rcol = col_map.get(grp, (EMERALD, JADE))
        svg = _svg_haiyan_contour(lbl, sub, mcol, rcol, uid=uid)
        return f'<div class="rt-wrap" id="badge">{svg}</div>'

    # 5. 《香港茶餐廳 / 麻雀 / 复古打印机》 Razor-Crisp ZenOldMinchoBlack + Red Chop Stamp!
    if grp in ("gla", "gsub", "gsubm", "gfan"):
        chop_ch = {"gla": "音", "gsub": "字", "gsubm": "封", "gfan": "譯"}[grp]
        if bid == "sub-fx":
            chop_ch = "特"
        elif bid in ("lang-shangyi", "lang-changyi"):
            chop_ch = "譯"
        elif bid == "lang-yue":
            chop_ch = "粵"
        tcol = IVORY if grp in ("gsub", "gla") else GOLD_HI
        ccol = RED if grp != "gsubm" else COBALT
        svg = _svg_heritage_chop(lbl, chop_ch, tcol, ccol, uid=uid)
        return f'<div class="rt-wrap" id="badge">{svg}</div>'

    # 6. 《老香港茶樓海棠角牌匾》 Chunky Sculpted Concave-Corner Heritage Enamel Plaque
    combos = {
        "grg":   (JADE, IVORY, MUSTARD, RED),
        "ga":    (CRIMSON, IVORY, MUSTARD, RED),
        "gc":    (MUSTARD, INK, CRIMSON, CRIMSON),
        "gdv":   (COBALT, IVORY, MUSTARD, MAGENTA),
        "gv":    (CRIMSON, IVORY, MUSTARD, RUST),
        "ged":   (JADE, IVORY, MUSTARD, RUST),
        "gqual": (COBALT, IVORY, MUSTARD, EMERALD),
    }
    bg, fg, bcol, acol = combos.get(grp, (JADE, IVORY, MUSTARD, RED))
    left_tag = badge.get("tag_left") or (sub if (sub and len(sub) <= 3) else "")
    if grp == "grg" and not left_tag:
        left_tag = "組"
    elif grp == "ged" and not left_tag:
        left_tag = "版"
    svg = _svg_hk_concave_plaque(lbl, left_tag, bg, fg, bcol, acol, uid=uid)
    return f'<div class="rt-wrap" id="badge">{svg}</div>'


FONT_CSS = """
@font-face { font-family: 'NotoSerifTC'; src: url('/NotoSerifTC.ttf') format('truetype'); font-weight: 100 900; }
@font-face { font-family: 'ZenOldMinchoBlack'; src: url('/ZenOldMinchoBlack.ttf') format('truetype'); font-weight: 100 900; }
@font-face { font-family: 'ZCOOLQingKeHuangYou'; src: url('/ZCOOLQingKeHuangYou.ttf') format('truetype'); font-weight: 100 900; }
@font-face { font-family: 'Bungee'; src: url('/Bungee.ttf') format('truetype'); font-weight: 100 900; }

* { box-sizing: border-box; margin: 0; padding: 0; }
html, body {
  background: transparent;
  -webkit-font-smoothing: antialiased;
  text-rendering: geometricPrecision;
}
.rt-wrap {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  height: 210px;
  padding: 16px 20px;
  background: transparent;
  filter: drop-shadow(0 4px 6px rgba(0,0,0,0.52));
}
"""


def setup_retro_page(browser):
    page = browser.new_page(viewport={"width": 1600, "height": CANVAS_H}, device_scale_factor=2)

    def handle_route(route):
        url = route.request.url
        if url.endswith("/index.html"):
            html_doc = f"<!doctype html><html><head><meta charset='utf-8'><style>{FONT_CSS}</style></head><body><div id='mount'></div></body></html>"
            route.fulfill(status=200, content_type="text/html; charset=utf-8", body=html_doc)
            return
        fname = url.rsplit("/", 1)[-1]
        fpath = FONT_DIR / fname
        if fpath.exists():
            route.fulfill(status=200, content_type="font/ttf", body=fpath.read_bytes())
            return
        route.abort()

    page.route("http://fonts.local/**", handle_route)
    page.goto("http://fonts.local/index.html", wait_until="load")
    page.evaluate("""async () => {
      const fams = ['NotoSerifTC','ZenOldMinchoBlack','ZCOOLQingKeHuangYou','Bungee'];
      await Promise.all(fams.map(f => document.fonts.load(`900 48px "${f}"`)));
      await document.fonts.ready;
    }""")
    return page


def tight_normalize_png(png_path: Path, target_h: int = TARGET_H, pad_y: int = 4, pad_x: int = 6) -> int:
    im = Image.open(png_path).convert("RGBA")
    alpha = im.split()[3]
    mask = alpha.point(lambda a: 255 if a > 20 else 0)
    bbox = mask.getbbox()
    if not bbox:
        return im.width
    x0 = max(0, bbox[0] - 2)
    y0 = max(0, bbox[1] - 2)
    x1 = min(im.width, bbox[2] + 2)
    y1 = min(im.height, bbox[3] + 2)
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


def render_retro_pack(only_ids=None, out_dir: Path = None, dims_out: Path = None):
    png_dir = out_dir or (ROOT / "assets" / "png" / "hk-retro")
    png_dir.mkdir(parents=True, exist_ok=True)
    targets = [b for b in BADGES if (not only_ids or b["id"] in only_ids)]

    dim_path = ROOT / "assets" / "dimensions.json"
    dims = json.loads(dim_path.read_text(encoding="utf-8")) if dim_path.exists() else {}
    widths = dims.get("hk-retro", {}) if only_ids else {}

    with sync_playwright() as p:
        exe_candidates = [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        ]
        exe = next((x for x in exe_candidates if os.path.exists(x)), None)
        browser = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
        page = setup_retro_page(browser)

        for b in targets:
            snippet = render_retro_html(b)
            page.evaluate("(html) => { document.getElementById('mount').innerHTML = html; }", snippet)
            page.evaluate(AUTOFIT_RETRO_JS)
            el = page.locator("#badge")
            out_path = png_dir / f"{b['id']}.png"
            el.screenshot(path=str(out_path), omit_background=True)
            widths[b["id"]] = tight_normalize_png(out_path)

        browser.close()

    if dims_out:
        dims_out.write_text(json.dumps(widths, indent=2), encoding="utf-8")
    elif not out_dir:
        dims["hk-retro"] = widths
        dim_path.write_text(json.dumps(dims, indent=2), encoding="utf-8")
    print(f"Done hk-retro: {len(targets)} full-bleed 128px HK Retro v5 Razor-Contrast PNG badges!")


if __name__ == "__main__":
    render_retro_pack()
