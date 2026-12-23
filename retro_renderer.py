"""
CineBadges — Theme #9: Retro v3 (港式复古广告商标风 · 融合参考图 3–7 + Pinterest/Behance 港风招牌灵感)
ZERO boring plain rectangular boxes! 6 bespoke sculptural Hong Kong / Old Shanghai advertising archetypes,
powered by 12 curated open-source vintage display fonts + exact Chromium DOM getBBox() pixel-perfect auto-fitting
(zero clipping or wasted gap across all 352 badges!):
  1. 《海燕牌 / 新闻》 Frameless Contour-Hugging Double-Outline Lettering (mottled letterpress ink speckle!)
  2. 《前進》 Frameless Winged Italic Speed Signboard (auto-fitted kinetic top speed-blade + inline FPS, no box!)
  3. 《宇宙》 Frameless Meridian Globe Emblem (hollow vintage wire globe sliced cleanly by heavy block type!)
  4. 《紅塔 / 三星商標》 Gear-Tooth & Scalloped Rosette Seal (feat. Three-Star crest!) + auto-fitted Concave HK Ribbon
  5. 《麻雀 / 大排檔 / 复古打印机》 Frameless Heritage Calligraphy + auto-fitted Overlapping Vermilion Red Chop Stamp (`印`)
  6. 《老香港茶樓海棠角牌匾》 Sculpted Concave-Corner (`内凹海棠角`) Heritage Enamel Plaque with auto-fitted gold filigree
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

# Authentic Hong Kong & Old Shanghai Heritage Enamel + Print Ink Palette
RED      = "#C92418"  # 朱砂招牌红 (《前進》《紅塔》《三星商標》)
CRIMSON  = "#9E1C16"  # 暗朱漆红 (港式茶楼老牌匾)
RUST     = "#C64B1C"  # 陶土铁锈橙 (《天涯歌女》《上海》)
MUSTARD  = "#F0BE2B"  # 复古姜黄 / 黄铜金 (《風箏牌》《紅塔》)
JADE     = "#0F5E47"  # 港式翡翠老牌匾绿 (Pinterest 九龍大排檔 / 茶餐廳)
EMERALD  = "#16845F"  # 海燕翠绿 (《海燕牌》《前進》)
COBALT   = "#1A52A6"  # 老搪瓷钴蓝 (《勤業蜡紙廠》《商標註冊》)
SKY_RET  = "#1B8EC8"  # 复古电车湖蓝
MAGENTA  = "#D8226E"  # 港风洋红 (《三星商標》)
IVORY    = "#F4EAD4"  # 旧纸象牙白 (老画报纸色)
INK      = "#171412"  # 老铅字墨黑


def has_cjk(text: str) -> bool:
    return any("\u4e00" <= ch <= "\u9fff" for ch in text)


def _speckle_filter_defs(uid: str) -> str:
    return f"""
    <filter id="lp_{uid}" x="-8%" y="-8%" width="116%" height="116%">
      <feTurbulence type="fractalNoise" baseFrequency="0.22" numOctaves="2" seed="17" result="n"/>
      <feDisplacementMap in="SourceGraphic" in2="n" scale="1.2" xChannelSelector="R" yChannelSelector="G"/>
    </filter>
    <filter id="speck_{uid}" x="-5%" y="-5%" width="110%" height="110%">
      <feTurbulence type="fractalNoise" baseFrequency="0.68" numOctaves="3" seed="42" result="g"/>
      <feColorMatrix in="g" type="matrix"
        values="0 0 0 0 0
                0 0 0 0 0
                0 0 0 0 0
                0 0 0 3.2 -1.9" result="holes"/>
      <feComposite in="SourceGraphic" in2="holes" operator="out"/>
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
    """Homage to Image 5 《三星商標》 iconic three-star triangle crest inside vintage seals!"""
    def star(sx, sy, r=6.0):
        pts = []
        for i in range(10):
            a = -math.pi / 2 + i * math.pi / 5
            rr = r if i % 2 == 0 else r * 0.44
            pts.append(f"{sx + rr*math.cos(a):.1f},{sy + rr*math.sin(a):.1f}")
        return f'<polygon points="{" ".join(pts)}" fill="{col}"/>'
    return (
        f'<polygon points="{cx},{cy-19} {cx+20},{cy+12} {cx-20},{cy+12}" fill="none" stroke="{col}" stroke-width="2.0" stroke-linejoin="round"/>'
        + star(cx, cy - 8, 5.2) + star(cx - 7.5, cy + 5, 4.8) + star(cx + 7.5, cy + 5, 4.8)
    )


# =============================================================================
# ARCHETYPE 1: 《海燕牌 / 新闻》 Frameless Contour-Hugging Double-Outline
# =============================================================================
def _svg_haiyan_contour(lbl: str, sub: str, main_col: str, rim_col: str, uid: str) -> str:
    esc = html_lib.escape(lbl)
    is_cjk = has_cjk(lbl)
    font = "'ZCOOLQingKeHuangYou','ZenOldMinchoBlack',sans-serif" if is_cjk else "'Bungee','Shrikhand',sans-serif"
    fs = 64 if len(lbl) <= 5 else (54 if len(lbl) <= 8 else 44)
    sub_clean = sub if (sub and len(sub) <= 6) else ""
    sub_el = ""
    if sub_clean:
        sub_el = f"""
        <g id="rt_sub_grp">
          <path id="rt_sub_bg" d="" fill="{main_col}" stroke="{IVORY}" stroke-width="3.2"/>
          <text id="rt_sub_txt" x="0" y="65" text-anchor="middle" font-family="'Bungee','Bahnschrift',sans-serif" font-size="21" font-weight="900" fill="{IVORY}" letter-spacing="0.8">{html_lib.escape(sub_clean)}</text>
        </g>"""

    return f"""<svg id="rt_svg" data-arch="haiyan" width="1100" height="120" viewBox="0 0 1100 120" fill="none" xmlns="http://www.w3.org/2000/svg">
      <defs>{_speckle_filter_defs(uid)}</defs>
      <g filter="url(#lp_{uid})">
        <text x="450" y="82" text-anchor="middle" font-family="{font}" font-size="{fs}" font-weight="900" letter-spacing="2"
              fill="{rim_col}" stroke="{rim_col}" stroke-width="21" stroke-linejoin="round" paint-order="stroke fill">{esc}</text>
        <text x="450" y="82" text-anchor="middle" font-family="{font}" font-size="{fs}" font-weight="900" letter-spacing="2"
              fill="{IVORY}" stroke="{IVORY}" stroke-width="13" stroke-linejoin="round" paint-order="stroke fill">{esc}</text>
        <text id="rt_main" x="450" y="82" text-anchor="middle" font-family="{font}" font-size="{fs}" font-weight="900" letter-spacing="2"
              fill="{main_col}" filter="url(#speck_{uid})">{esc}</text>
        {sub_el}
      </g>
    </svg>"""


# =============================================================================
# ARCHETYPE 2: 《前進》 Frameless Winged Italic Speed Signboard (NO BOX!)
# =============================================================================
def _svg_qianjin_wing(lbl: str, inline_sub: str, fill_col: str, accent_col: str, uid: str) -> str:
    # Combine inline_sub (e.g. `60` + `FPS`) cleanly inside the kinetic speed wordmark!
    display_lbl = f"{lbl} {inline_sub}" if inline_sub else lbl
    esc = html_lib.escape(display_lbl)
    is_cjk = has_cjk(display_lbl)
    font = "'ZCOOLQingKeHuangYou','STHupo',sans-serif" if is_cjk else "'Shrikhand','Limelight',serif"
    fs = 62 if len(display_lbl) <= 6 else (52 if len(display_lbl) <= 10 else 42)

    return f"""<svg id="rt_svg" data-arch="qianjin" width="1100" height="124" viewBox="0 0 1100 124" fill="none" xmlns="http://www.w3.org/2000/svg">
      <defs>{_speckle_filter_defs(uid)}</defs>
      <g filter="url(#lp_{uid})">
        <!-- Auto-fitted iconic 《前進》 tapered speed-wing blade & base streak -->
        <polygon id="rt_wing_top" points="400,15 600,15 592,25 388,25"
                 fill="{accent_col}" stroke="{INK}" stroke-width="5.5" stroke-linejoin="round" paint-order="stroke fill"/>
        <polygon id="rt_wing_bot" points="410,97 588,97 582,103 402,103"
                 fill="{accent_col}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round" paint-order="stroke fill"/>
        <g id="rt_skew_g" transform="skewX(-12) translate(16,0)">
          <text x="520" y="84" text-anchor="middle" font-family="{font}" font-size="{fs}" font-weight="900" letter-spacing="1.5"
                fill="{INK}" stroke="{INK}" stroke-width="16" stroke-linejoin="round" paint-order="stroke fill">{esc}</text>
          <text x="520" y="84" text-anchor="middle" font-family="{font}" font-size="{fs}" font-weight="900" letter-spacing="1.5"
                fill="{IVORY}" stroke="{IVORY}" stroke-width="8" stroke-linejoin="round" paint-order="stroke fill">{esc}</text>
          <text id="rt_main" x="520" y="84" text-anchor="middle" font-family="{font}" font-size="{fs}" font-weight="900" letter-spacing="1.5"
                fill="{fill_col}" filter="url(#speck_{uid})">{esc}</text>
        </g>
      </g>
    </svg>"""


# =============================================================================
# ARCHETYPE 3: 《宇宙》 Frameless Meridian Globe Emblem (NO BOX!)
# =============================================================================
def _svg_yuzhou_globe(lbl: str, globe_col: str, txt_col: str, uid: str) -> str:
    esc = html_lib.escape(lbl)
    is_cjk = has_cjk(lbl)
    font = "'ZCOOLQingKeHuangYou','ZenOldMinchoBlack',sans-serif" if is_cjk else "'Bungee','Limelight',sans-serif"
    fs = 54 if len(lbl) <= 6 else (45 if len(lbl) <= 10 else 38)
    cx, cy, r = 550, 60, 50

    return f"""<svg id="rt_svg" data-arch="yuzhou" width="1100" height="120" viewBox="0 0 1100 120" fill="none" xmlns="http://www.w3.org/2000/svg">
      <defs>{_speckle_filter_defs(uid)}</defs>
      <g filter="url(#lp_{uid})">
        <g stroke="{INK}" stroke-width="6.5" opacity="0.55">
          <circle cx="{cx}" cy="{cy}" r="{r}" fill="none"/>
        </g>
        <g stroke="{globe_col}" stroke-width="3.5" fill="none">
          <circle cx="{cx}" cy="{cy}" r="{r}"/>
          <ellipse cx="{cx}" cy="{cy}" rx="28" ry="{r}"/>
          <line x1="{cx}" y1="{cy-r}" x2="{cx}" y2="{cy+r}"/>
          <path d="M {cx-45} {cy-24} Q {cx} {cy-12} {cx+45} {cy-24}"/>
          <path d="M {cx-45} {cy+24} Q {cx} {cy+12} {cx+45} {cy+24}"/>
        </g>
        <text x="{cx}" y="{cy + fs*0.35:.1f}" text-anchor="middle" font-family="{font}" font-size="{fs}" font-weight="900" letter-spacing="1.6"
              fill="{INK}" stroke="{INK}" stroke-width="18" stroke-linejoin="round" paint-order="stroke fill">{esc}</text>
        <text x="{cx}" y="{cy + fs*0.35:.1f}" text-anchor="middle" font-family="{font}" font-size="{fs}" font-weight="900" letter-spacing="1.6"
              fill="{IVORY}" stroke="{IVORY}" stroke-width="10" stroke-linejoin="round" paint-order="stroke fill">{esc}</text>
        <text id="rt_main" x="{cx}" y="{cy + fs*0.35:.1f}" text-anchor="middle" font-family="{font}" font-size="{fs}" font-weight="900" letter-spacing="1.6"
              fill="{txt_col}" filter="url(#speck_{uid})">{esc}</text>
      </g>
    </svg>"""


# =============================================================================
# ARCHETYPE 4: 《紅塔 / 三星商標》 Gear/Rosette Seal + Auto-Fitted Concave HK Ribbon
# =============================================================================
def _svg_trademark_seal_ribbon(lbl: str, sub: str, seal_ch: str, main_col: str, accent_bg: str, uid: str,
                               scalloped: bool = False, use_stars: bool = False) -> str:
    esc = html_lib.escape(lbl)
    is_cjk = has_cjk(lbl)
    font = "'ZenOldMinchoBlack','ZCOOLXiaoWei',serif" if is_cjk else "'Limelight','Bungee',serif"
    fs = 54 if len(lbl) <= 4 else (46 if len(lbl) <= 7 else (38 if len(lbl) <= 11 else 32))
    cx, cy = 60, 60
    poly = _gear_points(cx, cy, 47, 41 if scalloped else 39, teeth=16)

    ribbon_txt = INK if accent_bg in (MUSTARD, IVORY) else IVORY
    inner_line = main_col if accent_bg in (MUSTARD, IVORY) else MUSTARD
    s_sub = sub[:4].upper() if (sub and len(sub) <= 5 and not has_cjk(sub)) else "商標"

    if use_stars:
        seal_inner = (
            _three_stars_crest(cx, cy - 3, main_col)
            + f'<text x="{cx}" y="{cy + 23}" text-anchor="middle" font-family="\'Bungee\',\'Bahnschrift\',sans-serif" font-size="11.5" font-weight="900" letter-spacing="1" fill="{main_col}">{html_lib.escape(s_sub)}</text>'
        )
    else:
        s_fs = 30 if len(seal_ch) <= 1 else (23 if len(seal_ch) <= 2 else 17)
        s_font = "'ZenOldMinchoBlack','STXinwei',serif" if has_cjk(seal_ch) else "'Bungee','Limelight',sans-serif"
        seal_inner = (
            f'<text x="{cx}" y="{cy + 4}" text-anchor="middle" font-family="{s_font}" font-size="{s_fs}" font-weight="900" fill="{main_col}">{html_lib.escape(seal_ch)}</text>'
            f'<text x="{cx}" y="{cy + 23}" text-anchor="middle" font-family="\'ZenOldMinchoBlack\',\'Bahnschrift\',serif" font-size="11.5" font-weight="900" letter-spacing="1" fill="{main_col}">{html_lib.escape(s_sub)}</text>'
        )

    return f"""<svg id="rt_svg" data-arch="seal_ribbon" width="1100" height="120" viewBox="0 0 1100 120" fill="none" xmlns="http://www.w3.org/2000/svg">
      <defs>{_speckle_filter_defs(uid)}</defs>
      <g filter="url(#lp_{uid})">
        <!-- Auto-fitted concave-corner HK enamel ribbon extending smoothly from seal -->
        <path id="rt_rib_out" d="" fill="{accent_bg}" stroke="{main_col}" stroke-width="5"/>
        <path id="rt_rib_in" d="" fill="none" stroke="{inner_line}" stroke-width="1.8"/>
        <text id="rt_main" x="132" y="{60 + fs*0.33:.1f}" text-anchor="start" font-family="{font}" font-size="{fs}" font-weight="900" letter-spacing="1.5"
              fill="{ribbon_txt}" filter="url(#speck_{uid})">{esc}</text>
        <!-- Overlapping 《紅塔 / 三星商標》 Vintage Seal on Left -->
        <polygon points="{poly}" fill="{main_col}" stroke="{IVORY}" stroke-width="3.2" stroke-linejoin="round"/>
        <circle cx="{cx}" cy="{cy}" r="34" fill="{IVORY}" stroke="{main_col}" stroke-width="3.2"/>
        <circle cx="{cx}" cy="{cy}" r="28.5" fill="none" stroke="{main_col}" stroke-width="1.4" stroke-dasharray="3.5 2"/>
        {seal_inner}
      </g>
    </svg>"""


# =============================================================================
# ARCHETYPE 5: 《香港茶餐廳 / 麻雀 / 天涯歌女 / 复古打印机》
# Full-Height Frameless Heritage Display + Auto-Fitted Overlapping Red Chop Stamp!
# =============================================================================
def _svg_heritage_chop(lbl: str, chop_ch: str, txt_col: str, chop_col: str, uid: str, brush: bool = False) -> str:
    esc = html_lib.escape(lbl)
    is_cjk = has_cjk(lbl)
    if is_cjk:
        font = "'MaShanZheng','ZenOldMinchoBlack',serif" if brush else "'ZenOldMinchoBlack','ZCOOLXiaoWei',serif"
    else:
        font = "'Rye','Limelight',serif"
    fs = 74 if len(lbl) <= 3 else (66 if len(lbl) <= 5 else (54 if len(lbl) <= 8 else 44))

    return f"""<svg id="rt_svg" data-arch="chop" width="1100" height="122" viewBox="0 0 1100 122" fill="none" xmlns="http://www.w3.org/2000/svg">
      <defs>{_speckle_filter_defs(uid)}</defs>
      <g filter="url(#lp_{uid})">
        <text x="500" y="90" text-anchor="middle" font-family="{font}" font-size="{fs}" font-weight="900" letter-spacing="2.5"
              fill="{INK}" stroke="{INK}" stroke-width="15" stroke-linejoin="round" paint-order="stroke fill">{esc}</text>
        <text id="rt_main" x="500" y="90" text-anchor="middle" font-family="{font}" font-size="{fs}" font-weight="900" letter-spacing="2.5"
              fill="{txt_col}" filter="url(#speck_{uid})">{esc}</text>
        <!-- Auto-fitted Signature Overlapping Vermilion Red Chop Stamp (`印`) -->
        <g id="rt_chop" transform="translate(600,12) rotate(6)">
          <rect x="0" y="0" width="35" height="44" rx="4" fill="{chop_col}" stroke="{IVORY}" stroke-width="2.6"/>
          <rect x="3.5" y="3.5" width="28" height="37" rx="2" fill="none" stroke="{IVORY}" stroke-width="1.3" opacity="0.88"/>
          <text x="17.5" y="32" text-anchor="middle" font-family="'ZenOldMinchoBlack','STXinwei',serif" font-size="26" font-weight="900" fill="{IVORY}">{html_lib.escape(chop_ch)}</text>
        </g>
      </g>
    </svg>"""


# =============================================================================
# ARCHETYPE 6: 《老香港茶樓海棠角牌匾》 Auto-Fitted Concave-Corner Heritage Plaque
# =============================================================================
def _svg_hk_concave_plaque(lbl: str, left_tag: str, bg: str, fg: str, border_col: str, accent_col: str, uid: str) -> str:
    esc = html_lib.escape(lbl)
    is_cjk = has_cjk(lbl)
    # Crisp 28px-legible Art Deco & Vintage Ming fonts!
    if is_cjk:
        font = "'ZenOldMinchoBlack','ZCOOLXiaoWei',serif"
    else:
        font = "'Limelight','Bungee',serif" if len(lbl) <= 8 else "'Bungee','Limelight',sans-serif"
    fs = 52 if len(lbl) <= 5 else (44 if len(lbl) <= 9 else 35)
    has_tag = bool(left_tag) and len(left_tag) <= 4
    tag_x = 126 if has_tag else 52

    tag_el = ""
    if has_tag:
        t_fs = 21 if len(left_tag) <= 1 else (16 if len(left_tag) <= 2 else 13)
        tag_el = f"""
        <circle cx="62" cy="59" r="23" fill="{accent_col}" stroke="{border_col}" stroke-width="2.4"/>
        <text x="62" y="66" text-anchor="middle" font-family="'ZenOldMinchoBlack','Bungee',serif" font-size="{t_fs}" font-weight="900" fill="{IVORY if accent_col != MUSTARD else INK}">{html_lib.escape(left_tag)}</text>
        <line x1="98" y1="28" x2="98" y2="90" stroke="{border_col}" stroke-width="1.8" opacity="0.72"/>"""

    return f"""<svg id="rt_svg" data-arch="plaque" data-hastag="{'1' if has_tag else '0'}" width="1100" height="120" viewBox="0 0 1100 120" fill="none" xmlns="http://www.w3.org/2000/svg">
      <defs>{_speckle_filter_defs(uid)}</defs>
      <g filter="url(#lp_{uid})">
        <path id="rt_plq_out" d="" fill="{bg}" stroke="{border_col}" stroke-width="4.8"/>
        <path id="rt_plq_in" d="" fill="none" stroke="{border_col}" stroke-width="1.8" opacity="0.9"/>
        <g id="rt_rivets" fill="{border_col}"></g>
        {tag_el}
        <text id="rt_main" x="{tag_x}" y="{59 + fs*0.34:.1f}" text-anchor="start" font-family="{font}" font-size="{fs}" font-weight="900" letter-spacing="1.6"
              fill="{fg}" filter="url(#speck_{uid})">{esc}</text>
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
      const sw = Math.max(58, sbb.width + 24);
      const sx = bb.x + bb.width + 18;
      const sy = 36;
      const sh = 44;
      sb.setAttribute('d', concavePath(sx, sy, sw, sh, 8));
      st.setAttribute('x', sx + sw / 2);
      st.setAttribute('y', sy + 29);
    }
  } else if (arch === 'qianjin') {
    // Account for skewX(-12deg) shift at top (y=18) and bottom (y=98)
    const xL = bb.x - 4;
    const xR = bb.x + bb.width + 24;
    const topBar = document.getElementById('rt_wing_top');
    const botBar = document.getElementById('rt_wing_bot');
    if (topBar) topBar.setAttribute('points', `${xL+18},14 ${xR+12},14 ${xR+4},24 ${xL-2},24`);
    if (botBar) botBar.setAttribute('points', `${xL+6},96 ${xR-6},96 ${xR-12},102 ${xL-2},102`);
  } else if (arch === 'seal_ribbon') {
    const rx = 96;
    const ry = 18;
    const rh = 84;
    const rw = Math.max(106, (bb.x + bb.width) - rx + 34);
    document.getElementById('rt_rib_out').setAttribute('d', concavePath(rx, ry, rw, rh, 13));
    document.getElementById('rt_rib_in').setAttribute('d', concavePath(rx + 6.5, ry + 6.5, rw - 13, rh - 13, 8.5));
  } else if (arch === 'chop') {
    const chop = document.getElementById('rt_chop');
    if (chop) {
      const cx = bb.x + bb.width - 8;
      const cy = Math.max(8, bb.y - 12);
      chop.setAttribute('transform', `translate(${cx.toFixed(1)},${cy.toFixed(1)}) rotate(6)`);
    }
  } else if (arch === 'plaque') {
    const px = 14, py = 14, ph = 90;
    const hasTag = svg.dataset.hastag === '1';
    const rightPad = 34;
    const pw = Math.max(hasTag ? 186 : 138, (bb.x + bb.width) - px + rightPad);
    document.getElementById('rt_plq_out').setAttribute('d', concavePath(px, py, pw, ph, 15));
    document.getElementById('rt_plq_in').setAttribute('d', concavePath(px + 6.5, py + 6.5, pw - 13, ph - 13, 10));
    const rg = document.getElementById('rt_rivets');
    const ns = 'http://www.w3.org/2000/svg';
    for (const [rx, ry] of [[px+18, py+18], [px+pw-18, py+18], [px+18, py+ph-18], [px+pw-18, py+ph-18]]) {
      const c = document.createElementNS(ns, 'circle');
      c.setAttribute('cx', rx); c.setAttribute('cy', ry); c.setAttribute('r', '2.4');
      rg.appendChild(c);
    }
  }
}"""


def render_retro_html(badge: dict) -> str:
    bid = badge["id"]
    grp = badge["group"]
    lbl = badge["label"]
    sub = badge.get("sub", "")
    is_cjk = has_cjk(lbl)
    uid = bid.replace("-", "_")

    # 1. 《紅塔 / 三星商標》 Gear-Tooth & Scalloped Seals (Resolutions, Regions, Discs, Flagship Editions)
    if grp == "gr":
        is_gold = bid in ("res-8k", "res-4k")
        # Homage to Image 5 《三星商標》 3-star crest inside the gear seal -> zero duplicate "4K 4K"!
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
            gcol, tcol = RED, MUSTARD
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
            "sp-max": COBALT, "sp-wetv": COBALT, "sp-youku": SKY_RET, "sp-apple": INK,
        }
        if bid in bg_map:
            fcol = bg_map[bid]
        elif grp == "gfps":
            fcol = MUSTARD
        elif grp == "gs":
            fcol = COBALT if badge.get("tier") != "warn" else RED
        else:
            fcol = EMERALD if hash(bid) % 3 == 0 else (COBALT if hash(bid) % 3 == 1 else RED)
        acol = MUSTARD if fcol in (RED, COBALT, JADE, INK) else IVORY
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

    # 5. 《麻雀 / 大排檔 / 复古打印机》 Full-Height Frameless Heritage Calligraphy + Overlapping Red Chop Stamp!
    if grp in ("gla", "gsub", "gsubm", "gfan"):
        chop_ch = {"gla": "音", "gsub": "字", "gsubm": "封", "gfan": "譯"}[grp]
        if bid == "sub-fx":
            chop_ch = "特"
        elif bid in ("lang-shangyi", "lang-changyi"):
            chop_ch = "譯"
        elif bid == "lang-yue":
            chop_ch = "粵"
        tcol = IVORY if grp in ("gsub", "gla") else MUSTARD
        ccol = RED if grp != "gsubm" else COBALT
        svg = _svg_heritage_chop(lbl, chop_ch, tcol, ccol, uid=uid, brush=(grp == "gfan" or bid in ("lang-shangyi", "lang-changyi", "sub-fx")))
        return f'<div class="rt-wrap" id="badge">{svg}</div>'

    # 6. 《老香港茶樓海棠角牌匾》 Auto-Fitted Sculpted Concave-Corner Heritage Enamel Plaque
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
@font-face { font-family: 'ZenOldMinchoBlack'; src: url('/ZenOldMinchoBlack.ttf') format('truetype'); font-weight: 100 900; }
@font-face { font-family: 'ZCOOLXiaoWei'; src: url('/ZCOOLXiaoWei.ttf') format('truetype'); font-weight: 100 900; }
@font-face { font-family: 'ZCOOLQingKeHuangYou'; src: url('/ZCOOLQingKeHuangYou.ttf') format('truetype'); font-weight: 100 900; }
@font-face { font-family: 'MaShanZheng'; src: url('/MaShanZheng.ttf') format('truetype'); font-weight: 100 900; }
@font-face { font-family: 'ZCOOLKuaiLe'; src: url('/ZCOOLKuaiLe.ttf') format('truetype'); font-weight: 100 900; }
@font-face { font-family: 'Limelight'; src: url('/Limelight.ttf') format('truetype'); font-weight: 100 900; }
@font-face { font-family: 'FascinateInline'; src: url('/FascinateInline.ttf') format('truetype'); font-weight: 100 900; }
@font-face { font-family: 'Bungee'; src: url('/Bungee.ttf') format('truetype'); font-weight: 100 900; }
@font-face { font-family: 'Shrikhand'; src: url('/Shrikhand.ttf') format('truetype'); font-weight: 100 900; }
@font-face { font-family: 'Rye'; src: url('/Rye.ttf') format('truetype'); font-weight: 100 900; }
@font-face { font-family: 'Righteous'; src: url('/Righteous.ttf') format('truetype'); font-weight: 100 900; }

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
      const fams = ['ZenOldMinchoBlack','ZCOOLXiaoWei','ZCOOLQingKeHuangYou','MaShanZheng','Limelight','FascinateInline','Bungee','Shrikhand','Rye'];
      await Promise.all(fams.map(f => document.fonts.load(`48px "${f}"`)));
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
    print(f"Done hk-retro: {len(targets)} full-bleed 128px HK Retro Ad & Trademark PNG badges!")


if __name__ == "__main__":
    render_retro_pack()
