"""
CineBadges — Theme #7: Monster Comic (东扭西歪手绘怪兽漫画风)
Directly inspired by crooked angular jagged comic-doodle typography (Image 2 reference)
paired with bespoke hand-drawn mischievous little monster emblems:
  - 100% custom polygonal crooked-wire SVG glyph engine (A-Z, 0-9, +, :, ., -, /, &)
    with jagged angular elbows, alternating crooked tilts (-11°..+11°), bouncing baselines,
    chunky comic ink outline + offset ink drop-shadow + vivid neo-pop candy/monster fills!
  - Bespoke hand-drawn cartoon little monster mascots per badge family (wide-eyed cyclops,
    mischievous Dolby twin monsters, spiky HDR rainbow chomper, howling DTS imp, googly
    Blu-ray disc monster, crooked rabbit-ear TV gremlin, speech-bubble FX monster, etc.)!
  - CJK characters rendered with matching SVG jagged-ink displacement filter + crooked
    alternating tilts + bouncing baseline + heavy comic ink contour so Chinese & English
    look 100% cohesive!
"""

import os
import json
import hashlib
import html as html_lib
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
from catalog import BADGES

ROOT = Path(__file__).resolve().parent
CANVAS_H = 196
TARGET_H = 128

# ---------------------------------------------------------------------------
# Bespoke Crooked Angular Comic Vector Font (modeled directly on Image 2!)
# Coordinate box per glyph: x in [0..44], y in [0..60] (y=6 top, y=54 baseline)
# Every letter is constructed from sharp jagged/crooked angular strokes!
# ---------------------------------------------------------------------------
MONSTER_GLYPHS = {
    "A": (42, ["M 7 54 L 18 14 L 24 6 L 37 52", "M 10 37 L 35 33"]),
    "B": (40, ["M 9 54 L 11 8 L 28 7 L 34 18 L 24 29 L 36 37 L 31 52 L 8 54", "M 11 29 L 27 28"]),
    "C": (38, ["M 34 14 L 21 6 L 9 18 L 7 41 L 19 54 L 35 46"]),
    "D": (42, ["M 9 54 L 11 7 L 28 11 L 37 25 L 33 44 L 19 54 L 8 53"]),
    "E": (38, ["M 33 8 L 11 11 L 8 53 L 34 49", "M 10 30 L 29 27"]),
    "F": (36, ["M 33 8 L 11 10 L 9 54", "M 10 30 L 29 27"]),
    "G": (42, ["M 34 14 L 20 6 L 8 20 L 9 43 L 22 54 L 36 47 L 35 30 L 23 32"]),
    "H": (42, ["M 10 8 L 8 54", "M 33 6 L 35 53", "M 9 31 L 34 27"]),
    "I": (24, ["M 7 10 L 19 7", "M 13 9 L 11 53", "M 6 53 L 19 50"]),
    "J": (34, ["M 26 7 L 28 42 L 18 54 L 7 45"]),
    "K": (42, ["M 10 7 L 9 54", "M 34 8 L 11 32 L 36 53"]),
    "L": (36, ["M 11 7 L 8 52 L 33 49"]),
    "M": (50, ["M 7 54 L 10 8 L 24 38 L 35 9 L 44 53"]),
    "N": (44, ["M 9 54 L 11 8 L 33 51 L 36 7"]),
    "O": (42, ["M 20 6 L 34 14 L 37 36 L 26 54 L 11 48 L 7 25 Z"]),
    "P": (40, ["M 10 54 L 11 8 L 32 10 L 35 24 L 22 33 L 11 30"]),
    "Q": (44, ["M 20 6 L 35 15 L 36 37 L 24 53 L 9 46 L 8 22 Z", "M 24 38 L 39 55"]),
    "R": (42, ["M 10 54 L 11 8 L 31 10 L 35 23 L 21 32 L 11 29", "M 21 31 L 36 54"]),
    "S": (38, ["M 33 12 L 18 7 L 9 18 L 15 29 L 33 35 L 29 50 L 14 54 L 7 46"]),
    "T": (38, ["M 6 11 L 35 7", "M 21 9 L 18 54"]),
    "U": (42, ["M 9 8 L 11 44 L 22 54 L 34 45 L 35 7"]),
    "V": (42, ["M 7 9 L 21 53 L 36 7"]),
    "W": (52, ["M 6 9 L 15 53 L 26 24 L 37 53 L 47 8"]),
    "X": (42, ["M 8 9 L 36 53", "M 35 8 L 7 53"]),
    "Y": (40, ["M 7 8 L 21 31 L 35 7", "M 21 31 L 18 54"]),
    "Z": (38, ["M 7 11 L 34 7 L 8 52 L 35 49"]),
    "0": (40, ["M 19 6 L 33 14 L 34 42 L 22 54 L 9 45 L 8 18 Z", "M 14 39 L 28 19"]),
    "1": (28, ["M 9 19 L 19 7 L 17 53", "M 9 53 L 25 51"]),
    "2": (38, ["M 8 18 L 19 7 L 33 14 L 31 27 L 9 52 L 35 50"]),
    "3": (38, ["M 9 12 L 26 7 L 34 18 L 19 29 L 34 38 L 28 52 L 9 50"]),
    "4": (42, ["M 29 54 L 31 7 L 7 37 L 37 33"]),
    "5": (38, ["M 33 8 L 12 9 L 9 29 L 27 26 L 35 38 L 27 52 L 9 50"]),
    "6": (40, ["M 31 9 L 16 11 L 8 28 L 10 47 L 23 54 L 34 43 L 31 30 L 12 31"]),
    "7": (38, ["M 7 10 L 35 7 L 15 54"]),
    "8": (40, ["M 19 6 L 32 13 L 29 26 L 14 29 L 9 17 Z", "M 14 29 L 33 35 L 32 49 L 19 54 L 8 46 L 10 34 Z"]),
    "9": (40, ["M 11 51 L 26 51 L 34 33 L 32 12 L 19 6 L 8 16 L 11 29 L 31 28"]),
    "+": (34, ["M 17 15 L 16 45", "M 4 31 L 30 29"]),
    "-": (26, ["M 4 31 L 22 29"]),
    ":": (18, ["M 8 18 L 11 22", "M 7 40 L 11 44"]),
    ".": (16, ["M 6 47 L 10 51"]),
    "/": (28, ["M 22 7 L 6 54"]),
    "&": (42, ["M 33 49 L 12 24 L 16 10 L 28 11 L 25 23 L 9 38 L 15 52 L 29 48 L 36 33"]),
    "'": (14, ["M 8 8 L 5 21"]),
    " ": (16, []),
}

# Pop-comic vibrant candy/monster palettes per group: (fill_top, fill_bot, spark_color)
COMIC_PALETTES = {
    "gr":    ("#FFE44D", "#FF8C1A", "#00F0FF"),  # Electric Banana-Orange + Cyan
    "gs":    ("#38F2FF", "#3B82F6", "#FFE44D"),  # Pop Sky-Blue + Yellow
    "gdisc": ("#60A5FA", "#A855F7", "#A3FF12"),  # Neon Disc Indigo + Slime
    "gv":    ("#FF5CA8", "#A855F7", "#FFE44D"),  # Bubblegum-Violet + Gold
    "gdv":   ("#C084FC", "#EC4899", "#00F5D4"),  # Monster Lavender + Mint
    "gvc":   ("#A3FF12", "#10B981", "#FF5CA8"),  # Toxic Slime Lime + Pink
    "gctn":  ("#00F0FF", "#22D3EE", "#FF7A1A"),  # Cyber Aqua + Tangerine
    "gbd":   ("#67E8F9", "#818CF8", "#FFE44D"),  # Pastel Cyan + Gold
    "gcs":   ("#FF9F1C", "#FF4D6D", "#38F2FF"),  # Sunset Punch + Cyan
    "ga":    ("#FF6B9D", "#7C3AED", "#FFE44D"),  # Sonic Pink-Purple + Gold
    "gc":    ("#FFD166", "#FB7185", "#00F0FF"),  # Warm Gold-Coral + Cyan
    "gfps":  ("#4ADE80", "#06B6D4", "#FFE44D"),  # Turbo Mint-Cyan + Yellow
    "ged":   ("#FFE066", "#F59E0B", "#FF4D94"),  # Crown Gold + Pink
    "gsp":   ("#FF5E7E", "#FF9F1C", "#38F2FF"),  # Pop Coral-Orange + Sky
    "gla":   ("#6EE7B7", "#38BDF8", "#FFE44D"),  # Fresh Mint + Gold
    "gsub":  ("#FFE44D", "#FF5CA8", "#00F0FF"),  # FX Star Gold-Pink + Cyan
    "gsfmt": ("#38F2FF", "#C084FC", "#A3FF12"),  # Aqua-Lilac + Lime
    "gsubm": ("#93C5FD", "#34D399", "#FFE44D"),  # Soft Sky-Mint + Gold
    "greg":  ("#FDE047", "#FB7185", "#38F2FF"),  # Stamp Gold-Rose + Cyan
    "gqual": ("#A3FF12", "#38F2FF", "#FF5CA8"),  # Neon Acid + Pink
    "grg":   ("#C4B5FD", "#38F2FF", "#FFE44D"),  # Crew Violet-Cyan + Gold
    "gfan":  ("#FDA4AF", "#F472B6", "#A3FF12"),  # Fansub Pink + Lime
}


def has_cjk(text: str) -> bool:
    return any("\u4e00" <= ch <= "\u9fff" for ch in text)


def _seed_val(key: str, idx: int) -> float:
    h = hashlib.md5(f"{key}:{idx}".encode("utf-8")).digest()
    return (h[0] / 255.0) * 2.0 - 1.0  # [-1.0, 1.0]


def _render_crooked_word_svg(text: str, seed_key: str, c1: str, c2: str, scale: float = 1.05, uid: str = "m") -> str:
    """Renders an ASCII string using our bespoke crooked angular comic vector glyphs!"""
    up = text.upper()
    x_cursor = 14.0
    back_shadow = []
    ink_outline = []
    color_strokes = []
    gloss_strokes = []

    for i, ch in enumerate(up):
        adv, paths = MONSTER_GLYPHS.get(ch, MONSTER_GLYPHS[" "])
        if not paths:
            x_cursor += 25.0
            continue
        # Wild alternating "东扭西歪" tilt + playful baseline bounce!
        s1 = _seed_val(seed_key, i * 3 + 1)
        s2 = _seed_val(seed_key, i * 3 + 2)
        s3 = _seed_val(seed_key, i * 3 + 3)
        base_sign = -1.0 if i % 2 == 0 else 1.0
        angle = base_sign * (5.5 + abs(s1) * 6.5)  # +/- 5.5° .. 12°
        dy = s2 * 4.8
        sc = 0.94 + (s3 + 1.0) * 0.06  # 0.94 .. 1.06

        cx = x_cursor + adv * 0.5
        cy = 34.0
        tf = f"translate({x_cursor:.1f}, {6.0 + dy:.1f}) rotate({angle:.1f} {adv*0.5:.1f} 30) scale({sc:.2f})"
        tf_sh = f"translate({x_cursor + 4.0:.1f}, {11.0 + dy:.1f}) rotate({angle:.1f} {adv*0.5:.1f} 30) scale({sc:.2f})"

        for p in paths:
            back_shadow.append(f'<path d="{p}" transform="{tf_sh}"/>')
            ink_outline.append(f'<path d="{p}" transform="{tf}"/>')
            color_strokes.append(f'<path d="{p}" transform="{tf}"/>')
            gloss_strokes.append(f'<path d="{p}" transform="translate(-1.3,-1.3) {tf}"/>')

        x_cursor += adv * 0.94 + 3.5

    total_w = int(round(x_cursor + 18))
    total_h = 78
    sw_w = int(round(total_w * scale))
    sw_h = int(round(total_h * scale))
    gid = f"cg_{uid}"

    return f"""<svg width="{sw_w}" height="{sw_h}" viewBox="0 0 {total_w} {total_h}" fill="none" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stop-color="{c1}"/>
          <stop offset="100%" stop-color="{c2}"/>
        </linearGradient>
      </defs>
      <g stroke="#04050A" stroke-width="17" stroke-linecap="square" stroke-linejoin="miter" opacity="0.88">{"".join(back_shadow)}</g>
      <g stroke="#0A0C14" stroke-width="15.5" stroke-linecap="square" stroke-linejoin="miter">{"".join(ink_outline)}</g>
      <g stroke="url(#{gid})" stroke-width="7.8" stroke-linecap="square" stroke-linejoin="miter">{"".join(color_strokes)}</g>
      <g stroke="#FFFFFF" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="miter" opacity="0.72">{"".join(gloss_strokes)}</g>
    </svg>"""


def _monster_mascot_svg(badge: dict, c1: str, c2: str, spk: str) -> str:
    """
    14 bespoke hand-drawn mischievous little monster doodles (angular crooked comic style!)
    so every category / flagship logo has real personality & playful monster flair!
    """
    bid = badge["id"]
    grp = badge["group"]
    icon = badge.get("icon", "star")

    # 1. Dolby Twin Monsters (opposing crooked D-monsters peeking at each other!)
    if icon == "dolby" or bid.startswith("dv-") or (grp == "gv" and "dv" in bid):
        return f"""<svg width="86" height="72" viewBox="0 0 92 78" fill="none">
          <g stroke="#090B12" stroke-width="4.5" stroke-linejoin="miter">
            <!-- Left D-Monster -->
            <path d="M9 14 L29 11 L43 24 L41 56 L27 67 L7 64 Z" fill="{c1}"/>
            <polygon points="10,14 5,3 18,11" fill="{spk}"/>
            <circle cx="25" cy="33" r="7.5" fill="#FFFFFF"/>
            <circle cx="27" cy="33" r="3.4" fill="#090B12" stroke="none"/>
            <path d="M16 50 L23 47 L28 52 L34 48" stroke="#090B12" stroke-width="3.5" fill="none"/>
            <!-- Right D-Monster -->
            <path d="M83 13 L63 11 L49 25 L51 56 L65 67 L85 63 Z" fill="{c2}"/>
            <polygon points="82,13 87,2 73,11" fill="{spk}"/>
            <circle cx="66" cy="34" r="6.5" fill="#FFFFFF"/>
            <circle cx="64" cy="34" r="3" fill="#090B12" stroke="none"/>
            <path d="M58 50 L65 53 L71 48 L77 51" stroke="#090B12" stroke-width="3.5" fill="none"/>
          </g>
        </svg>"""

    # 2. 4K / 8K / Resolution: Spiky Crowned Cyclops Monster!
    if grp == "gr":
        return f"""<svg width="70" height="74" viewBox="0 0 74 78" fill="none">
          <g stroke="#090B12" stroke-width="4.5" stroke-linejoin="miter">
            <!-- Tilted Jagged Crown -->
            <polygon points="17,22 21,6 32,16 42,4 48,17 58,9 55,24" fill="{spk}"/>
            <!-- Crooked Monster Blob Body -->
            <path d="M13 28 L25 19 L51 21 L63 35 L58 64 L36 72 L12 63 L8 42 Z" fill="{c1}"/>
            <!-- Giant Googly Cyclops Eye -->
            <circle cx="37" cy="40" r="12.5" fill="#FFFFFF"/>
            <circle cx="40" cy="39" r="5.5" fill="#090B12" stroke="none"/>
            <circle cx="42" cy="37" r="2" fill="#FFFFFF" stroke="none"/>
            <!-- Goofy Jagged Fang Grin -->
            <path d="M21 56 L30 59 L42 58 L51 54" stroke="#090B12" stroke-width="4" fill="none"/>
            <polygon points="27,58 31,66 35,58" fill="#FFFFFF" stroke-width="2.5"/>
            <polygon points="40,57 44,64 47,56" fill="#FFFFFF" stroke-width="2.5"/>
          </g>
        </svg>"""

    # 3. HDR / Dynamic Range / Prism: Spiky Rainbow Zap Monster!
    if icon == "prism" or grp == "gv":
        return f"""<svg width="74" height="74" viewBox="0 0 78 78" fill="none">
          <g stroke="#090B12" stroke-width="4.2" stroke-linejoin="miter">
            <!-- Jagged Lightning Spikes -->
            <polygon points="15,24 6,8 25,17 34,3 44,17 62,7 55,25 71,32 58,47 67,65 48,60 36,74 26,59 9,64 18,46 6,34" fill="{c1}"/>
            <!-- Asymmetric Googly Eyes -->
            <circle cx="30" cy="36" r="8" fill="#FFFFFF"/>
            <circle cx="32" cy="36" r="3.5" fill="#090B12" stroke="none"/>
            <circle cx="48" cy="34" r="6" fill="#FFFFFF"/>
            <circle cx="47" cy="35" r="2.8" fill="#090B12" stroke="none"/>
            <!-- Zigzag Mouth -->
            <path d="M25 50 L33 46 L40 52 L48 47 L53 51" stroke="#090B12" stroke-width="3.8" fill="none"/>
          </g>
        </svg>"""

    # 4. DTS / Audio Shout Imp!
    if icon == "dts" or grp in ("ga", "gc"):
        return f"""<svg width="76" height="72" viewBox="0 0 82 76" fill="none">
          <g stroke="#090B12" stroke-width="4.4" stroke-linejoin="miter">
            <!-- Roaring Little Monster Head -->
            <path d="M12 18 L24 7 L43 13 L50 32 L44 59 L22 66 L7 52 Z" fill="{c1}"/>
            <polygon points="15,16 9,3 25,11" fill="{spk}"/>
            <!-- Wide Shout Mouth -->
            <polygon points="24,38 45,32 46,53 26,56" fill="#090B12"/>
            <polygon points="28,38 32,45 36,37" fill="#FFFFFF" stroke="none"/>
            <polygon points="37,54 41,47 44,53" fill="#FFFFFF" stroke="none"/>
            <!-- Crazy Eye -->
            <circle cx="24" cy="24" r="7" fill="#FFFFFF"/>
            <circle cx="26" cy="24" r="3" fill="#090B12" stroke="none"/>
            <!-- Jagged Sound Lightning Waves -->
            <path d="M56 22 L66 15 L61 28 L73 24" stroke="{spk}" stroke-width="5.5" fill="none" stroke-linecap="square"/>
            <path d="M56 46 L68 43 L62 55 L75 56" stroke="{c2}" stroke-width="5.5" fill="none" stroke-linecap="square"/>
          </g>
        </svg>"""

    # 5a. Edition Region & Collector Stamp: Crooked Jagged Ticket/Stamp Monster!
    if grp == "greg":
        return f"""<svg width="72" height="72" viewBox="0 0 76 76" fill="none">
          <g stroke="#090B12" stroke-width="4.4" stroke-linejoin="miter">
            <!-- Crooked Jagged Wax-Seal / Collector Stamp Monster -->
            <polygon points="38,5 50,13 65,12 63,28 73,41 61,51 64,66 47,63 36,73 25,62 10,65 14,49 4,38 15,27 12,12 27,14" fill="{c1}"/>
            <circle cx="29" cy="34" r="7.5" fill="#FFFFFF"/>
            <circle cx="31" cy="34" r="3.4" fill="#090B12" stroke="none"/>
            <circle cx="48" cy="33" r="6" fill="#FFFFFF"/>
            <circle cx="46" cy="34" r="2.8" fill="#090B12" stroke="none"/>
            <path d="M27 50 L36 46 L43 52 L51 47" stroke="#090B12" stroke-width="3.8" fill="none"/>
          </g>
        </svg>"""

    # 5b. Blu-ray / Disc / Remux: Googly Chomping Disc Monster!
    if icon in ("disc", "remux") or grp in ("gs", "gdisc"):
        return f"""<svg width="70" height="70" viewBox="0 0 74 74" fill="none">
          <g stroke="#090B12" stroke-width="4.4" stroke-linejoin="miter">
            <!-- Crooked Polygonal Disc Body -->
            <polygon points="36,5 60,14 69,38 57,63 32,69 10,56 6,29 19,10" fill="{c1}"/>
            <circle cx="37" cy="38" r="10" fill="#090B12"/>
            <!-- Two Googly Eyes Peeking Top -->
            <circle cx="25" cy="24" r="8" fill="#FFFFFF"/>
            <circle cx="27" cy="24" r="3.4" fill="#090B12" stroke="none"/>
            <circle cx="48" cy="22" r="6.5" fill="#FFFFFF"/>
            <circle cx="47" cy="23" r="3" fill="#090B12" stroke="none"/>
            <!-- Cheeky Little Fang -->
            <path d="M23 54 L36 58 L51 53" stroke="#090B12" stroke-width="4" fill="none"/>
            <polygon points="41,56 45,64 49,54" fill="#FFFFFF" stroke-width="2.5"/>
          </g>
        </svg>"""

    # 6a. Flagship Streaming Bespoke Monsters: Netflix, ViuTV, Disney+, Bilibili!
    if bid == "sp-netflix":
        return f"""<svg width="68" height="74" viewBox="0 0 72 78" fill="none">
          <g stroke="#090B12" stroke-width="4.4" stroke-linejoin="miter">
            <!-- Devil Horns on Crimson Monster N -->
            <polygon points="15,17 8,3 26,13" fill="#FFE44D"/>
            <polygon points="56,15 65,2 47,12" fill="#FFE44D"/>
            <polygon points="12,70 14,15 29,14 45,44 44,13 60,15 58,69 44,70 28,39 27,70" fill="#FF2A4B"/>
            <!-- Peeking Mischievous Eyes -->
            <circle cx="23" cy="28" r="6.5" fill="#FFFFFF"/>
            <circle cx="25" cy="28" r="3" fill="#090B12" stroke="none"/>
            <circle cx="50" cy="28" r="6" fill="#FFFFFF"/>
            <circle cx="48" cy="28" r="2.8" fill="#090B12" stroke="none"/>
          </g>
        </svg>"""

    if bid == "sp-viutv":
        return f"""<svg width="74" height="72" viewBox="0 0 78 76" fill="none">
          <g stroke="#090B12" stroke-width="4.4" stroke-linejoin="miter">
            <!-- Bouncing Yellow Eyeball Mascot on Blue TV Pod -->
            <circle cx="24" cy="18" r="11.5" fill="#FFE44D"/>
            <circle cx="25" cy="18" r="5" fill="#090B12" stroke="none"/>
            <circle cx="27" cy="16" r="2" fill="#FFFFFF" stroke="none"/>
            <polygon points="10,33 67,27 71,65 13,70" fill="#00B8FF"/>
            <circle cx="32" cy="48" r="6.5" fill="#FFFFFF"/>
            <circle cx="34" cy="48" r="3" fill="#090B12" stroke="none"/>
            <circle cx="51" cy="46" r="5.5" fill="#FFFFFF"/>
            <circle cx="50" cy="47" r="2.5" fill="#090B12" stroke="none"/>
            <path d="M31 60 L42 63 L54 58" stroke="#090B12" stroke-width="3.8" fill="none"/>
            <polygon points="46,60 50,67 53,58" fill="#FFFFFF" stroke-width="2.4"/>
          </g>
        </svg>"""

    if bid == "sp-disney":
        return f"""<svg width="74" height="72" viewBox="0 0 78 76" fill="none">
          <g stroke="#090B12" stroke-width="4.2" stroke-linejoin="miter">
            <path d="M8 58 C18 22 46 14 66 28" stroke="#38F2FF" stroke-width="7" fill="none"/>
            <polygon points="48,6 55,22 73,23 59,35 64,53 48,43 32,53 37,35 23,23 41,22" fill="#FFE44D"/>
            <circle cx="43" cy="31" r="5.5" fill="#FFFFFF"/>
            <circle cx="44" cy="31" r="2.5" fill="#090B12" stroke="none"/>
            <circle cx="54" cy="30" r="4.8" fill="#FFFFFF"/>
            <circle cx="53" cy="31" r="2.2" fill="#090B12" stroke="none"/>
          </g>
        </svg>"""

    # 6b. Streaming / TV / Bilibili: Crooked Rabbit-Ear TV Gremlin!
    if grp == "gsp" or icon in ("tv", "sp_bili", "sp_play", "sp_nf", "sp_disney", "sp_apple", "sp_max", "sp_prime"):
        return f"""<svg width="74" height="74" viewBox="0 0 78 78" fill="none">
          <g stroke="#090B12" stroke-width="4.4" stroke-linejoin="miter">
            <!-- Crooked Antenna Horns -->
            <path d="M26 22 L15 5 L21 12" stroke="{spk}" stroke-width="5.5" fill="none"/>
            <path d="M51 21 L64 4 L57 12" stroke="{spk}" stroke-width="5.5" fill="none"/>
            <!-- Crooked TV Monster Box -->
            <polygon points="10,24 67,19 71,62 12,67" fill="{c1}"/>
            <polygon points="17,30 61,26 64,56 18,60" fill="#131726" stroke-width="3"/>
            <!-- Mischievous Screen Eyes -->
            <circle cx="31" cy="42" r="7.5" fill="#FFFFFF"/>
            <circle cx="33" cy="42" r="3.2" fill="#090B12" stroke="none"/>
            <circle cx="49" cy="40" r="5.5" fill="#FFFFFF"/>
            <circle cx="48" cy="41" r="2.6" fill="#090B12" stroke="none"/>
            <path d="M33 52 L41 49 L48 53" stroke="{spk}" stroke-width="3.5" fill="none"/>
          </g>
        </svg>"""

    # 7. Subtitles / FX / Formats / Mount / Fansubs: Cheeky Speech-Bubble Monster!
    if grp in ("gsub", "gsfmt", "gsubm", "gfan") or icon == "sub":
        fx_spark = '<polygon points="12,3 15,10 22,12 15,15 12,22 9,15 2,12 9,10" fill="#FFE44D" stroke-width="2.2"/>' if bid == "sub-fx" else ""
        return f"""<svg width="76" height="74" viewBox="0 0 80 78" fill="none">
          <g stroke="#090B12" stroke-width="4.4" stroke-linejoin="miter">
            <!-- Crooked Speech Bubble Monster -->
            <polygon points="11,18 69,13 73,54 39,57 23,72 26,57 9,55" fill="{c1}"/>
            <!-- Googly Eyes -->
            <circle cx="30" cy="33" r="7.5" fill="#FFFFFF"/>
            <circle cx="32" cy="33" r="3.4" fill="#090B12" stroke="none"/>
            <circle cx="52" cy="31" r="6" fill="#FFFFFF"/>
            <circle cx="50" cy="32" r="2.8" fill="#090B12" stroke="none"/>
            <!-- Silly Sticking-Out Tongue -->
            <path d="M33 46 L50 44" stroke="#090B12" stroke-width="4"/>
            <path d="M40 45 L42 56 L49 54 L47 44 Z" fill="#FF4D94" stroke-width="2.8"/>
            <!-- Comic Sparkle Stars -->
            <polygon points="70,4 72,11 78,13 72,15 70,22 68,15 62,13 68,11" fill="{spk}" stroke-width="2.2"/>
            {fx_spark}
          </g>
        </svg>"""

    # 8a. Release Groups: Punk Spiky-Hair Crew Mascot!
    if grp == "grg":
        return f"""<svg width="74" height="74" viewBox="0 0 78 78" fill="none">
          <g stroke="#090B12" stroke-width="4.4" stroke-linejoin="miter">
            <!-- Punk Mohican Spikes -->
            <polygon points="18,25 12,7 29,18 39,3 48,18 65,6 58,26 67,56 40,68 11,57" fill="{c1}"/>
            <!-- Cool Jagged Visor / Eyes -->
            <polygon points="17,31 62,28 59,44 20,46" fill="#090B12"/>
            <polygon points="24,35 37,34 35,41 25,42" fill="{spk}" stroke="none"/>
            <polygon points="44,34 55,33 54,40 45,41" fill="{spk}" stroke="none"/>
            <!-- Smirk Grin -->
            <path d="M28 55 L40 58 L53 52" stroke="#090B12" stroke-width="4" fill="none"/>
          </g>
        </svg>"""

    # 8b. Codec / Container / Bit Depth: Spiky Cyber-Bug Monster!
    if grp in ("gvc", "gctn", "gbd", "gcs") or icon == "chip":
        return f"""<svg width="72" height="72" viewBox="0 0 76 76" fill="none">
          <g stroke="#090B12" stroke-width="4.2" stroke-linejoin="miter">
            <!-- Wiggly Bug Legs -->
            <path d="M16 28 L4 22 M15 44 L3 48 M60 27 L72 20 M61 45 L73 50" stroke="{spk}" stroke-width="5.5"/>
            <path d="M27 16 L22 4 M49 16 L55 5" stroke="{spk}" stroke-width="5.5"/>
            <!-- Crooked Hex Bug Body -->
            <polygon points="18,17 58,15 63,56 15,59" fill="{c1}"/>
            <circle cx="29" cy="34" r="7.5" fill="#FFFFFF"/>
            <circle cx="31" cy="34" r="3.2" fill="#090B12" stroke="none"/>
            <circle cx="49" cy="33" r="6.5" fill="#FFFFFF"/>
            <circle cx="47" cy="34" r="3" fill="#090B12" stroke="none"/>
            <path d="M26 48 L34 45 L41 49 L49 46" stroke="#090B12" stroke-width="3.6" fill="none"/>
          </g>
        </svg>"""

    # 9. FPS: Frantic Speed-Running Blob Monster!
    if grp == "gfps" or icon == "fps":
        return f"""<svg width="74" height="72" viewBox="0 0 78 76" fill="none">
          <g stroke="#090B12" stroke-width="4.2" stroke-linejoin="miter">
            <!-- Speed Lines -->
            <path d="M4 24 L17 24 M2 38 L15 38 M6 52 L19 52" stroke="{spk}" stroke-width="5"/>
            <!-- Leaning Forward Speedy Monster -->
            <polygon points="24,14 63,11 71,44 55,59 19,56" fill="{c1}"/>
            <!-- Running Crooked Legs -->
            <path d="M32 57 L24 70 L34 71 M52 57 L64 67 L73 61" stroke="{c2}" stroke-width="5.5" fill="none"/>
            <circle cx="43" cy="29" r="7.5" fill="#FFFFFF"/>
            <circle cx="46" cy="29" r="3.4" fill="#090B12" stroke="none"/>
            <circle cx="59" cy="28" r="5.5" fill="#FFFFFF"/>
            <circle cx="61" cy="28" r="2.6" fill="#090B12" stroke="none"/>
            <path d="M42 44 L58 41" stroke="#090B12" stroke-width="4"/>
          </g>
        </svg>"""

    # 10. Default / Edition / Languages / Quality: Quirky Jagged Comic Star-King Monster!
    return f"""<svg width="72" height="72" viewBox="0 0 76 76" fill="none">
      <g stroke="#090B12" stroke-width="4.4" stroke-linejoin="miter">
        <polygon points="38,5 48,24 70,22 55,40 64,63 40,54 20,67 23,43 7,28 28,24" fill="{c1}"/>
        <circle cx="32" cy="36" r="6.8" fill="#FFFFFF"/>
        <circle cx="34" cy="36" r="3" fill="#090B12" stroke="none"/>
        <circle cx="46" cy="35" r="5.5" fill="#FFFFFF"/>
        <circle cx="45" cy="36" r="2.5" fill="#090B12" stroke="none"/>
        <path d="M31 48 L39 51 L48 47" stroke="#090B12" stroke-width="3.6" fill="none"/>
      </g>
    </svg>"""


def _render_crooked_cjk_html(text: str, seed_key: str, c1: str, c2: str, fs: int = 62) -> str:
    """Renders CJK characters with wild alternating tilts, bounce, comic ink outline & jagged brush filter!"""
    spans = []
    for i, ch in enumerate(text):
        s1 = _seed_val(seed_key, i * 5 + 1)
        s2 = _seed_val(seed_key, i * 5 + 2)
        sign = -1.0 if i % 2 == 0 else 1.0
        angle = sign * (5.0 + abs(s1) * 6.5)
        dy = s2 * 5.0
        col = c1 if i % 2 == 0 else c2
        spans.append(
            f'<span class="mc-cjk-ch" style="font-size:{fs}px;color:{col};'
            f'transform:translateY({dy:.1f}px) rotate({angle:.1f}deg);">{html_lib.escape(ch)}</span>'
        )
    return f'<span class="mc-cjk-wrap">{"".join(spans)}</span>'


BASE_CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body {
  background: transparent;
  -webkit-font-smoothing: antialiased;
  text-rendering: geometricPrecision;
}
.m-wrap {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  height: 196px;
  padding: 20px 28px;
  background: transparent;
}
.m-inner {
  display: inline-flex;
  align-items: center;
  gap: 8px;
}
.mc-cjk-wrap {
  display: inline-flex;
  align-items: center;
  gap: 2px;
  filter: url(#comic_jagged) drop-shadow(4px 5px 0px rgba(4,5,10,0.92));
}
.mc-cjk-ch {
  display: inline-block;
  font-family: 'Noto Sans SC', 'Microsoft YaHei', sans-serif;
  font-weight: 900;
  line-height: 1.05;
  -webkit-text-stroke: 11px #090B12;
  paint-order: stroke fill;
}
.m-tag {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 4px 10px;
  border: 4.5px solid #090B12;
  border-radius: 6px;
  font-family: 'Arial Black', 'Bahnschrift', sans-serif;
  font-weight: 900;
  font-size: 24px;
  color: #090B12;
  line-height: 1;
  transform: rotate(-6deg);
  box-shadow: 3px 4px 0 #05060A;
}
"""

SHARED_SVG = """
<svg width="0" height="0" style="position:absolute;width:0;height:0;overflow:hidden">
  <defs>
    <!-- Subtle organic hand-inked comic edge wobble for CJK characters -->
    <filter id="comic_jagged" x="-10%" y="-10%" width="120%" height="120%">
      <feTurbulence type="fractalNoise" baseFrequency="0.06" numOctaves="2" seed="7" result="noise"/>
      <feDisplacementMap in="SourceGraphic" in2="noise" scale="2.8" xChannelSelector="R" yChannelSelector="G"/>
    </filter>
  </defs>
</svg>
"""


def render_monster_html(badge: dict) -> str:
    bid = badge["id"]
    grp = badge["group"]
    lbl = badge["label"]
    sub = badge.get("sub", "")
    c1, c2, spk = COMIC_PALETTES.get(grp, ("#FFE44D", "#FF5CA8", "#00F0FF"))

    mascot = _monster_mascot_svg(badge, c1, c2, spk)

    # Split mixed CJK + ASCII cleanly so ASCII uses our bespoke Image-2 crooked vector font!
    if not has_cjk(lbl):
        n = len(lbl)
        scale = 1.28 if n <= 3 else (1.12 if n <= 6 else (0.98 if n <= 9 else 0.86))
        word_html = _render_crooked_word_svg(lbl, bid, c1, c2, scale=scale, uid=bid.replace("-", "_"))
    else:
        fs = 62 if len(lbl) <= 4 else 54
        word_html = _render_crooked_cjk_html(lbl, bid, c1, c2, fs=fs)

    sub_html = ""
    if sub and len(sub) <= 5 and not has_cjk(sub) and grp in ("gr", "gsfmt", "gsub", "gsubm", "greg", "gqual"):
        # Crooked hand-drawn comic polygon sub-tag (zero straight rectangles!)
        w_tag = max(62, len(sub) * 20 + 26)
        sub_html = f"""<svg width="{w_tag}" height="50" viewBox="0 0 {w_tag} 50" fill="none" style="margin-left:2px;">
          <polygon points="8,11 {w_tag-4},5 {w_tag-9},42 4,45" fill="#05060A" transform="translate(3,4)"/>
          <polygon points="8,11 {w_tag-4},5 {w_tag-9},42 4,45" fill="{spk}" stroke="#090B12" stroke-width="4.5" stroke-linejoin="miter"/>
          <text x="{w_tag/2:.1f}" y="33" text-anchor="middle" font-family="'Arial Black','Bahnschrift',sans-serif" font-weight="900" font-size="22" fill="#090B12" transform="rotate(-5 {w_tag/2:.1f} 26)">{html_lib.escape(sub)}</text>
        </svg>"""

    return f"""<div class="m-wrap" id="badge">
      <div class="m-inner">
        {mascot}{word_html}{sub_html}
      </div>
    </div>"""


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


def render_monster_pack(only_ids=None, out_dir: Path = None):
    png_dir = out_dir or (ROOT / "assets" / "png" / "monster-comic")
    png_dir.mkdir(parents=True, exist_ok=True)
    targets = [b for b in BADGES if (not only_ids or b["id"] in only_ids)]

    dim_path = ROOT / "assets" / "dimensions.json"
    dims = json.loads(dim_path.read_text(encoding="utf-8")) if dim_path.exists() else {}
    widths = dims.get("monster-comic", {}) if only_ids else {}

    with sync_playwright() as p:
        exe_candidates = [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        ]
        exe = next((x for x in exe_candidates if os.path.exists(x)), None)
        browser = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
        page = browser.new_page(viewport={"width": 1600, "height": CANVAS_H}, device_scale_factor=2)
        page.set_content(f"<!doctype html><html><head><meta charset='utf-8'><style>{BASE_CSS}</style></head><body>{SHARED_SVG}<div id='mount'></div></body></html>")

        for b in targets:
            snippet = render_monster_html(b)
            page.evaluate("(html) => { document.getElementById('mount').innerHTML = html; }", snippet)
            el = page.locator("#badge")
            out_path = png_dir / f"{b['id']}.png"
            el.screenshot(path=str(out_path), omit_background=True)
            widths[b["id"]] = tight_normalize_png(out_path)

        browser.close()

    if not out_dir:
        dims["monster-comic"] = widths
        dim_path.write_text(json.dumps(dims, indent=2), encoding="utf-8")
    print(f"Done monster-comic: {len(targets)} full-bleed 128px hand-drawn monster comic PNG badges!")


if __name__ == "__main__":
    render_monster_pack()
