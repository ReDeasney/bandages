"""
CineBadges — Theme #8: Mirror v3 (镜面折射立体线框风 · 源自《留白 · Mirror surface》)
Captures the exact architectural & optical poetry of the Mirror Surface references:
  1. Razor-sharp architectural geometric foreground wireframe (mitered right-angle corners, luminous white)
  2. Recessed blurred mirror-reflection plane shifted up-left (-dx, -dy) in curated gallery tones
     (Champagne Gold, Dusty Rose, Glacier Ice, Wisteria Mist, Celadon Mint)
  3. True HOLLOW 3D glass-cube perspective connecting rays ONLY at key geometric corner vertices
     (directional gradient front-white -> recessed mirror color), keeping authentic hollow "留白" interior!
  4. CJK badges auto-fit open 4-corner 3D glass-prism perspective brackets via exact Chromium DOM getBBox(),
     keeping Hanzi tall, bold, luminous, and crystal-clear even at 28px card scale!
"""

import os
import json
import html as html_lib
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
from catalog import BADGES

ROOT = Path(__file__).resolve().parent
CANVAS_H = 200
TARGET_H = 128

# Curated editorial mirror-reflection tones (echoing Image 1 Champagne Gold & Image 2 Dusty Rose!)
MIRROR_PALETTES = {
    "gr":    ("#F0C972", "#F0C972"),  # Champagne Gold (Image 1 signature!)
    "gs":    ("#76D7FC", "#76D7FC"),  # Glacier Ice Blue
    "gdisc": ("#86BCFD", "#86BCFD"),  # Optical Sapphire Mist
    "gv":    ("#F38792", "#F38792"),  # Dusty Rose Coral (Image 2 signature!)
    "gdv":   ("#C9A2FA", "#C9A2FA"),  # Wisteria Lavender
    "gvc":   ("#6EE8C0", "#6EE8C0"),  # Celadon Mint
    "gctn":  ("#7CDCF8", "#7CDCF8"),  # Frosted Sky
    "gbd":   ("#82E8F2", "#82E8F2"),  # Aqua Frost
    "gcs":   ("#F4B876", "#F4B876"),  # Warm Amber Glass
    "ga":    ("#F38B96", "#F38B96"),  # Dusty Rose (Audio warmth)
    "gc":    ("#F0C972", "#F0C972"),  # Champagne Gold
    "gfps":  ("#6EE8C0", "#6EE8C0"),  # Celadon Mint
    "ged":   ("#F0C972", "#F0C972"),  # Champagne Gold
    "gsp":   ("#F38792", "#F38792"),  # Dusty Rose Coral
    "gla":   ("#F0C972", "#F0C972"),  # Champagne Gold
    "gsub":  ("#F38792", "#F38792"),  # Dusty Rose Coral
    "gsfmt": ("#76D7FC", "#76D7FC"),  # Glacier Ice
    "gsubm": ("#A0C6FC", "#A0C6FC"),  # Soft Periwinkle
    "greg":  ("#F0C972", "#F0C972"),  # Champagne Gold
    "gqual": ("#6EE8C0", "#6EE8C0"),  # Celadon Mint
    "grg":   ("#C9A2FA", "#C9A2FA"),  # Wisteria Lavender
    "gfan":  ("#F38792", "#F38792"),  # Dusty Rose Coral
}

# 100% coverage of every non-CJK glyph across all 352 badges
ARCH_GLYPHS = {
    "A": (42, ["M 5 54 L 21 6 L 37 54", "M 11 38 L 31 38"], [(21, 6), (5, 54), (37, 54)]),
    "B": (38, ["M 7 54 L 7 6 L 23 6 C 33 6 33 28 23 28 L 7 28", "M 23 28 C 35 28 35 54 23 54 L 7 54"], [(7, 6), (25, 6), (32, 28), (7, 54), (27, 54)]),
    "C": (38, ["M 34 14 C 29 5 11 5 7 17 L 7 43 C 11 55 29 55 34 46"], [(34, 14), (11, 7), (7, 46), (34, 46)]),
    "D": (40, ["M 7 54 L 7 6 L 20 6 C 36 6 36 54 20 54 Z"], [(7, 6), (23, 7), (35, 30), (7, 54)]),
    "E": (35, ["M 31 6 L 7 6 L 7 54 L 31 54", "M 7 29 L 27 29"], [(7, 6), (31, 6), (27, 29), (7, 54), (31, 54)]),
    "F": (33, ["M 30 6 L 7 6 L 7 54", "M 7 29 L 25 29"], [(7, 6), (30, 6), (25, 29), (7, 54)]),
    "G": (40, ["M 35 14 C 30 5 11 5 7 17 L 7 43 C 11 55 30 55 35 46 L 35 30 L 21 30"], [(35, 14), (11, 7), (7, 46), (35, 30), (35, 48)]),
    "H": (40, ["M 7 6 L 7 54", "M 33 6 L 33 54", "M 7 29 L 33 29"], [(7, 6), (33, 6), (7, 54), (33, 54)]),
    "I": (20, ["M 10 6 L 10 54", "M 4 6 L 16 6", "M 4 54 L 16 54"], [(4, 6), (16, 6), (4, 54), (16, 54)]),
    "J": (32, ["M 25 6 L 25 42 C 25 55 8 56 6 44"], [(25, 6), (25, 46), (6, 44)]),
    "K": (38, ["M 7 6 L 7 54", "M 33 6 L 7 31 L 34 54"], [(7, 6), (33, 6), (7, 54), (34, 54)]),
    "L": (32, ["M 7 6 L 7 54 L 30 54"], [(7, 6), (7, 54), (30, 54)]),
    "M": (48, ["M 6 54 L 6 6 L 24 37 L 42 6 L 42 54"], [(6, 6), (42, 6), (24, 37), (6, 54), (42, 54)]),
    "N": (40, ["M 7 54 L 7 6 L 33 54 L 33 6"], [(7, 6), (33, 6), (7, 54), (33, 54)]),
    "O": (42, ["M 7 17 C 7 5 35 5 35 17 L 35 43 C 35 55 7 55 7 43 Z"], [(11, 7), (32, 9), (35, 44), (10, 51)]),
    "P": (36, ["M 7 54 L 7 6 L 24 6 C 34 6 34 31 24 31 L 7 31"], [(7, 6), (26, 6), (32, 22), (7, 54)]),
    "Q": (42, ["M 7 17 C 7 5 35 5 35 17 L 35 43 C 35 55 7 55 7 43 Z", "M 24 41 L 38 56"], [(11, 7), (32, 9), (38, 56), (10, 51)]),
    "R": (38, ["M 7 54 L 7 6 L 24 6 C 34 6 34 30 24 30 L 7 30", "M 21 30 L 34 54"], [(7, 6), (26, 6), (7, 54), (34, 54)]),
    "S": (36, ["M 31 13 C 28 5 9 5 7 16 C 6 26 16 28 24 31 C 34 34 35 48 25 53 C 16 56 7 52 5 44"], [(31, 13), (10, 8), (32, 42), (5, 44)]),
    "T": (36, ["M 4 6 L 32 6", "M 18 6 L 18 54"], [(4, 6), (32, 6), (18, 54)]),
    "U": (40, ["M 7 6 L 7 41 C 7 56 33 56 33 41 L 33 6"], [(7, 6), (33, 6), (10, 51), (31, 50)]),
    "V": (40, ["M 5 6 L 20 54 L 35 6"], [(5, 6), (35, 6), (20, 54)]),
    "W": (50, ["M 5 6 L 14 54 L 25 21 L 36 54 L 45 6"], [(5, 6), (45, 6), (14, 54), (36, 54)]),
    "X": (38, ["M 6 6 L 32 54", "M 32 6 L 6 54"], [(6, 6), (32, 6), (6, 54), (32, 54)]),
    "Y": (38, ["M 5 6 L 19 30 L 33 6", "M 19 30 L 19 54"], [(5, 6), (33, 6), (19, 54)]),
    "Z": (36, ["M 6 6 L 31 6 L 6 54 L 31 54"], [(6, 6), (31, 6), (6, 54), (31, 54)]),
    "0": (40, ["M 7 17 C 7 5 33 5 33 17 L 33 43 C 33 55 7 55 7 43 Z", "M 11 45 L 29 15"], [(11, 7), (30, 9), (33, 45), (10, 51)]),
    "1": (24, ["M 6 16 L 16 6 L 16 54", "M 6 54 L 22 54"], [(16, 6), (6, 54), (22, 54)]),
    "2": (36, ["M 6 17 C 8 5 31 5 31 18 C 31 28 20 34 6 54 L 32 54"], [(10, 8), (30, 18), (6, 54), (32, 54)]),
    "3": (36, ["M 7 12 C 11 5 31 5 31 17 C 31 26 24 29 15 29 C 26 29 33 34 33 43 C 33 55 11 56 6 47"], [(7, 12), (30, 16), (32, 44), (6, 47)]),
    "4": (40, ["M 29 54 L 29 6 L 5 39 L 36 39"], [(29, 6), (5, 39), (36, 39), (29, 54)]),
    "5": (36, ["M 31 6 L 9 6 L 7 28 C 12 24 32 24 32 40 C 32 55 11 56 6 47"], [(9, 6), (31, 6), (31, 41), (6, 47)]),
    "6": (38, ["M 30 9 C 24 4 8 8 7 27 L 7 42 C 7 56 32 56 32 41 C 32 28 11 26 7 37"], [(30, 9), (9, 15), (31, 44), (10, 52)]),
    "7": (36, ["M 5 6 L 32 6 L 14 54"], [(5, 6), (32, 6), (14, 54)]),
    "8": (38, ["M 19 29 C 7 29 7 6 19 6 C 31 6 31 29 19 29 C 5 29 5 54 19 54 C 33 54 33 29 19 29"], [(10, 12), (28, 12), (32, 44), (8, 46)]),
    "9": (38, ["M 8 51 C 14 56 30 52 31 33 L 31 18 C 31 4 7 4 7 19 C 7 32 27 34 31 23"], [(10, 10), (30, 12), (30, 44), (8, 51)]),
    "+": (30, ["M 15 16 L 15 44", "M 3 30 L 27 30"], [(15, 16), (27, 30), (15, 44)]),
    "-": (22, ["M 4 30 L 18 30"], [(4, 30), (18, 30)]),
    ":": (14, ["M 7 19 L 7 24", "M 7 38 L 7 43"], [(7, 21), (7, 41)]),
    ".": (14, ["M 7 50 L 7 54"], [(7, 52)]),
    "·": (20, ["M 10 25 L 15 30 L 10 35 L 5 30 Z"], [(10, 25), (15, 30)]),
    "/": (24, ["M 20 6 L 4 54"], [(20, 6), (4, 54)]),
    "&": (40, ["M 33 52 L 11 23 C 7 15 13 6 21 6 C 29 6 30 16 23 23 L 9 36 C 4 42 8 54 19 54 C 28 54 33 46 35 37"], [(16, 7), (33, 52), (8, 46)]),
    "'": (12, ["M 6 6 L 5 18"], [(6, 6)]),
    " ": (15, [], []),
}


def has_cjk(text: str) -> bool:
    return any("\u4e00" <= ch <= "\u9fff" for ch in text)


def _mirror_icon_paths(badge: dict):
    bid = badge["id"]
    icon = badge.get("icon", "star")

    if icon == "dolby" or bid.startswith("dv-") or (badge["group"] == "gv" and "dv" in bid):
        return 66, [
            "M 4 8 L 16 8 C 28 8 30 18 30 30 C 30 42 28 52 16 52 L 4 52 Z",
            "M 62 8 L 50 8 C 38 8 36 18 36 30 C 36 42 38 52 50 52 L 62 52 Z",
        ], [(4, 8), (62, 8), (4, 52), (62, 52)]

    if icon == "prism" or bid.startswith("vis-hdr"):
        return 50, [
            "M 7 22 L 7 38", "M 19 13 L 19 47", "M 31 6 L 31 54", "M 43 16 L 43 44"
        ], [(7, 22), (31, 6), (43, 16), (31, 54)]

    if icon == "dts":
        return 52, [
            "M 11 24 C 17 24 17 36 11 36 C 5 36 5 24 11 24",
            "M 25 16 C 34 22 34 38 25 44",
            "M 37 8 C 50 18 50 42 37 52",
        ], [(11, 24), (37, 8), (37, 52)]

    if icon == "remux":
        return 54, [
            "M 27 6 L 50 30 L 27 54 L 4 30 Z",
            "M 27 18 L 38 30 L 27 42 L 16 30 Z",
        ], [(27, 6), (50, 30), (27, 54), (4, 30)]

    if icon == "disc":
        return 54, [
            "M 27 6 C 42 6 50 16 50 30 C 50 44 42 54 27 54 C 12 54 4 44 4 30 C 4 16 12 6 27 6",
            "M 27 22 C 32 22 35 25 35 30 C 35 35 32 38 27 38 C 22 38 19 35 19 30 C 19 25 22 22 27 22",
        ], [(27, 6), (48, 20), (27, 54), (6, 38)]

    if icon == "sp_bili":
        return 58, [
            "M 16 6 L 24 15", "M 42 6 L 34 15",
            "M 5 15 L 53 15 L 53 51 L 5 51 Z",
            "M 19 29 L 19 38", "M 39 29 L 39 38",
        ], [(16, 6), (42, 6), (5, 15), (53, 15), (5, 51), (53, 51)]

    if icon == "sp_yt":
        return 58, [
            "M 5 12 L 53 12 L 53 48 L 5 48 Z",
            "M 23 21 L 39 30 L 23 39 Z",
        ], [(5, 12), (53, 12), (5, 48), (53, 48)]

    if icon == "tv":
        return 56, [
            "M 5 10 L 51 10 L 51 42 L 5 42 Z",
            "M 17 52 L 39 52",
        ], [(5, 10), (51, 10), (5, 42), (51, 42)]

    if icon == "sub":
        return 56, [
            "M 5 10 L 51 10 L 51 48 L 5 48 Z",
            "M 14 27 L 31 27", "M 14 38 L 41 38",
        ], [(5, 10), (51, 10), (5, 48), (51, 48)]

    return 0, [], []


def _render_mirror_ascii_svg(badge: dict, text: str, mirror_col: str, scale: float, uid: str) -> str:
    dx, dy = -13.5, -10.5
    pad_l, pad_t = 22.0, 20.0
    x_cur = pad_l
    is_long = len(text) >= 9
    letter_gap = 3.4 if is_long else 5.0
    sw_front = 5.4 if is_long else 4.9

    all_paths = []
    all_verts = []

    if badge["id"] not in ("res-8k", "res-4k", "res-2k", "ed-imax", "ed-imax-e", "sp-netflix", "sp-viutv", "sp-tvb", "rg-frds"):
        iw, ipaths, iverts = _mirror_icon_paths(badge)
        if iw > 0:
            for p in ipaths:
                all_paths.append(f'<path d="{p}" transform="translate({x_cur:.1f},{pad_t:.1f})"/>')
            for vx, vy in iverts:
                all_verts.append((x_cur + vx, pad_t + vy))
            # Generous breathing room between emblem & typography (fixes DD+DOLBY / DD+ATMOS spacing!)
            x_cur += iw + 20.0

    for ch in text.upper():
        adv, paths, verts = ARCH_GLYPHS.get(ch, ARCH_GLYPHS[" "])
        if paths:
            for p in paths:
                all_paths.append(f'<path d="{p}" transform="translate({x_cur:.1f},{pad_t:.1f})"/>')
            for vx, vy in verts:
                all_verts.append((x_cur + vx, pad_t + vy))
        x_cur += adv + letter_gap

    total_w = int(round(x_cur + 14))
    total_h = int(round(pad_t + 68))
    sw_w = int(round(total_w * scale))
    sw_h = int(round(total_h * scale))

    ray_lines = []
    for vx, vy in all_verts:
        ray_lines.append(
            f'<line x1="{vx:.1f}" y1="{vy:.1f}" x2="{vx + dx:.1f}" y2="{vy + dy:.1f}" '
            f'stroke="url(#mrg_{uid})" stroke-width="3.7" stroke-linecap="round"/>'
        )

    paths_str = "".join(all_paths)
    return f"""<svg width="{sw_w}" height="{sw_h}" viewBox="0 0 {total_w} {total_h}" fill="none" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <filter id="mbl_{uid}" x="-22%" y="-22%" width="144%" height="144%">
          <feGaussianBlur stdDeviation="1.65"/>
        </filter>
        <filter id="mray_{uid}" x="-22%" y="-22%" width="144%" height="144%">
          <feGaussianBlur stdDeviation="0.85"/>
        </filter>
        <linearGradient id="mrg_{uid}" x1="1" y1="1" x2="0" y2="0">
          <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.94"/>
          <stop offset="52%" stop-color="{mirror_col}" stop-opacity="0.78"/>
          <stop offset="100%" stop-color="{mirror_col}" stop-opacity="0.96"/>
        </linearGradient>
      </defs>
      <!-- 1. Recessed Blurred Mirror Plane (Back) -->
      <g transform="translate({dx:.1f},{dy:.1f})" stroke="{mirror_col}" stroke-width="{sw_front + 0.3:.1f}" stroke-linecap="square" stroke-linejoin="miter" stroke-miterlimit="3.2" filter="url(#mbl_{uid})" opacity="0.98">
        {paths_str}
      </g>
      <!-- 2. Corner-Only 3D Glass Prism Perspective Rays (True 留白 Hollowness!) -->
      <g filter="url(#mray_{uid})" opacity="0.84">
        {"".join(ray_lines)}
      </g>
      <!-- 3. Crisp Luminous Foreground Architectural Wireframe -->
      <g stroke="#FFFFFF" stroke-width="{sw_front:.1f}" stroke-linecap="square" stroke-linejoin="miter" stroke-miterlimit="3.2">
        {paths_str}
      </g>
    </svg>"""


def _render_mirror_cjk_svg(text: str, mirror_col: str, uid: str) -> str:
    """
    Renders CJK badges in full-height 《留白 · Mirror surface》 architectural glass-cube style:
      - Open 4-corner 3D prism L-brackets auto-fitted via Chromium DOM getBBox()!
      - NO microscopic bottom caption shrinking the Hanzi -> crisp & full-height at 28px!
    """
    esc = html_lib.escape(text)
    fs = 66 if len(text) <= 4 else (58 if len(text) <= 6 else 50)
    dx, dy = -12.5, -9.5

    return f"""<svg id="cjk_svg" width="820" height="140" viewBox="0 0 820 140" fill="none" xmlns="http://www.w3.org/2000/svg" data-dx="{dx}" data-dy="{dy}">
      <defs>
        <filter id="cmbl_{uid}" x="-20%" y="-20%" width="140%" height="140%">
          <feGaussianBlur stdDeviation="1.7"/>
        </filter>
        <filter id="cmray_{uid}" x="-20%" y="-20%" width="140%" height="140%">
          <feGaussianBlur stdDeviation="0.8"/>
        </filter>
        <linearGradient id="cmrg_{uid}" x1="1" y1="1" x2="0" y2="0">
          <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.92"/>
          <stop offset="100%" stop-color="{mirror_col}" stop-opacity="0.95"/>
        </linearGradient>
      </defs>
      <!-- 1. Recessed Blurred Mirror Plane -->
      <g transform="translate({dx},{dy})" filter="url(#cmbl_{uid})" opacity="0.98">
        <g id="cjk_c_back" stroke="{mirror_col}" stroke-width="3.6" stroke-linecap="square" stroke-linejoin="miter"></g>
        <text id="cjk_t_back" x="410" y="95" text-anchor="middle" font-family="'DengXian','Microsoft YaHei','Noto Sans SC',sans-serif" font-size="{fs}" font-weight="500" letter-spacing="4" fill="{mirror_col}">{esc}</text>
      </g>
      <!-- 2. Open Corner 3D Perspective Rays -->
      <g id="cjk_rays" filter="url(#cmray_{uid})" opacity="0.84" stroke="url(#cmrg_{uid})" stroke-width="3.2" stroke-linecap="round"></g>
      <!-- 3. Crisp Luminous Foreground Architectural Corners + Hanzi -->
      <g id="cjk_c_front" stroke="#FFFFFF" stroke-width="3.4" stroke-linecap="square" stroke-linejoin="miter" opacity="0.92"></g>
      <text id="cjk_t_front" x="410" y="95" text-anchor="middle" font-family="'DengXian','Microsoft YaHei','Noto Sans SC',sans-serif" font-size="{fs}" font-weight="500" letter-spacing="4" fill="#FFFFFF">{esc}</text>
    </svg>"""


BASE_CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body {
  background: transparent;
  -webkit-font-smoothing: antialiased;
  text-rendering: geometricPrecision;
}
.mr-wrap {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  height: 200px;
  padding: 16px 22px;
  background: transparent;
}
.mr-inner {
  display: inline-flex;
  align-items: center;
  gap: 10px;
}
.mr-micro {
  font-family: 'Century Gothic', 'Bahnschrift', 'Segoe UI', sans-serif;
  font-weight: 700;
  font-size: 24px;
  letter-spacing: 0.34em;
  line-height: 1;
  text-transform: uppercase;
  white-space: nowrap;
  padding-top: 8px;
  opacity: 0.96;
}
"""

AUTOFIT_CJK_JS = """() => {
  const svg = document.getElementById('cjk_svg');
  if (!svg) return;
  const txt = document.getElementById('cjk_t_front');
  const bb = txt.getBBox();
  const dx = parseFloat(svg.dataset.dx);
  const dy = parseFloat(svg.dataset.dy);
  const padX = 16, padY = 10, t = 15;
  const x0 = bb.x - padX, y0 = bb.y - padY;
  const x1 = bb.x + bb.width + padX, y1 = bb.y + bb.height + padY;
  const paths = [
    `M ${x0} ${y0+t} L ${x0} ${y0} L ${x0+t} ${y0}`,
    `M ${x1-t} ${y0} L ${x1} ${y0} L ${x1} ${y0+t}`,
    `M ${x0} ${y1-t} L ${x0} ${y1} L ${x0+t} ${y1}`,
    `M ${x1-t} ${y1} L ${x1} ${y1} L ${x1} ${y1-t}`,
  ];
  const ns = 'http://www.w3.org/2000/svg';
  const cf = document.getElementById('cjk_c_front');
  const cb = document.getElementById('cjk_c_back');
  const rg = document.getElementById('cjk_rays');
  for (const d of paths) {
    const p1 = document.createElementNS(ns, 'path'); p1.setAttribute('d', d); cf.appendChild(p1);
    const p2 = document.createElementNS(ns, 'path'); p2.setAttribute('d', d); cb.appendChild(p2);
  }
  const verts = [[x0,y0],[x1,y0],[x0,y1],[x1,y1]];
  for (const [vx, vy] of verts) {
    const ln = document.createElementNS(ns, 'line');
    ln.setAttribute('x1', vx); ln.setAttribute('y1', vy);
    ln.setAttribute('x2', vx + dx); ln.setAttribute('y2', vy + dy);
    rg.appendChild(ln);
  }
  // Tightly fit SVG viewBox & width to the actual Hanzi + 3D mirror offset so sibling micro-subtext sits snug!
  const vx0 = Math.floor(x0 + dx - 10);
  const vy0 = Math.floor(y0 + dy - 10);
  const vw = Math.ceil((x1 + 10) - vx0);
  const vh = Math.ceil((y1 + 10) - vy0);
  svg.setAttribute('viewBox', `${vx0} ${vy0} ${vw} ${vh}`);
  svg.setAttribute('width', String(vw));
  svg.setAttribute('height', String(vh));
}"""


def render_mirror_html(badge: dict) -> str:
    bid = badge["id"]
    grp = badge["group"]
    lbl = badge["label"]
    sub = badge.get("sub", "")
    mirror_col, micro_col = MIRROR_PALETTES.get(grp, ("#F0C972", "#F0C972"))
    uid = bid.replace("-", "_")

    if not has_cjk(lbl):
        n = len(lbl)
        scale = 1.24 if n <= 3 else (1.08 if n <= 6 else (0.94 if n <= 10 else 0.84))
        main_html = _render_mirror_ascii_svg(badge, lbl, mirror_col, scale=scale, uid=uid)
        micro_html = ""
        if sub and len(sub) <= 6 and not has_cjk(sub) and grp in ("gr", "gfps", "gsfmt", "gsub", "gsubm", "greg", "gqual"):
            micro_html = f'<span class="mr-micro" style="color:{micro_col};">{html_lib.escape(sub)}</span>'
        return f'<div class="mr-wrap" id="badge"><div class="mr-inner">{main_html}{micro_html}</div></div>'
    else:
        main_html = _render_mirror_cjk_svg(lbl, mirror_col, uid=uid)
        micro_html = ""
        if sub and len(sub) <= 5 and not has_cjk(sub) and grp in ("gsub", "greg", "gqual"):
            micro_html = f'<span class="mr-micro" style="color:{micro_col};">{html_lib.escape(sub)}</span>'
        return f'<div class="mr-wrap" id="badge"><div class="mr-inner">{main_html}{micro_html}</div></div>'


def tight_normalize_png(png_path: Path, target_h: int = TARGET_H, pad_y: int = 4, pad_x: int = 8) -> int:
    im = Image.open(png_path).convert("RGBA")
    alpha = im.split()[3]
    mask = alpha.point(lambda a: 255 if a > 16 else 0)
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
    max_aspect = 4.8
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


def render_mirror_pack(only_ids=None, out_dir: Path = None, dims_out: Path = None):
    png_dir = out_dir or (ROOT / "assets" / "png" / "mirror-surface")
    png_dir.mkdir(parents=True, exist_ok=True)
    targets = [b for b in BADGES if (not only_ids or b["id"] in only_ids)]

    dim_path = ROOT / "assets" / "dimensions.json"
    dims = json.loads(dim_path.read_text(encoding="utf-8")) if dim_path.exists() else {}
    widths = dims.get("mirror-surface", {}) if only_ids else {}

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
            snippet = render_mirror_html(b)
            page.evaluate("(html) => { document.getElementById('mount').innerHTML = html; }", snippet)
            page.evaluate(AUTOFIT_CJK_JS)
            el = page.locator("#badge")
            out_path = png_dir / f"{b['id']}.png"
            el.screenshot(path=str(out_path), omit_background=True)
            widths[b["id"]] = tight_normalize_png(out_path)

        browser.close()

    if dims_out:
        dims_out.write_text(json.dumps(widths, indent=2), encoding="utf-8")
    elif not out_dir:
        dims["mirror-surface"] = widths
        dim_path.write_text(json.dumps(dims, indent=2), encoding="utf-8")
    print(f"Done mirror-surface: {len(targets)} full-bleed 128px 3D mirror wireframe PNG badges!")


if __name__ == "__main__":
    render_mirror_pack()
