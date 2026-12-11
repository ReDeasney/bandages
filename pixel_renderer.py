"""
CineBadges — Style 4: Pixel Retro (复古 16-bit 像素影院风)
True pixel-grid 16-bit arcade/console badge renderer:
  - 32px logical pixel canvas -> 4x nearest-neighbor upscale -> exact 128px height PNG
  - Handcrafted 11x11 pixel-art sprite icons with 2-tone shading
  - Custom bold 6x9 arcade bitmap font + 5x7 mini pixel font + 12px true pixel CJK (SimSun bitmap)
  - Authentic 16-bit chamfered pixel frame with highlight/shadow bevel & subtle CRT dither sheen
  - Also exports 100% pure <rect shape-rendering="crispEdges"> pixel-art SVG (zero font dependency!)
"""

import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from catalog import BADGES

ROOT = Path(__file__).resolve().parent
SCALE = 4
LOGICAL_H = 32

# ---------------------------------------------------------------------------
# Color helpers
# ---------------------------------------------------------------------------
def hex_rgb(h: str):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def mix(c1, c2, t: float):
    return tuple(int(round(a + (b - a) * t)) for a, b in zip(c1, c2))


def lighten(rgb, t=0.38):
    return mix(rgb, (255, 255, 255), t)


def darken(rgb, t=0.45):
    return mix(rgb, (10, 12, 20), t)


def rgba(rgb, a=255):
    return (rgb[0], rgb[1], rgb[2], a)


def has_cjk(text: str) -> bool:
    return any("\u4e00" <= ch <= "\u9fff" for ch in text)


# ---------------------------------------------------------------------------
# Handcrafted 11x11 Pixel-Art Sprite Icons
# Legend: '.' = empty, '#' = primary accent, '+' = bright highlight, '-' = dark shade
# Special '1'..'5' for 5-band HDR rainbow prism!
# ---------------------------------------------------------------------------
SPRITES = {
    "dolby": [
        "...........",
        "++++...++++",
        "+##+...+--+",
        "+###+.+###+",
        "+###+.+###+",
        "+###+.+###+",
        "+###+.+###+",
        "+###+.+###+",
        "+##+...+--+",
        "----...----",
        "...........",
    ],
    "dts": [
        "...........",
        ".......++..",
        "........+#.",
        "....++...#.",
        ".++..+#..#.",
        "+++...#..#.",
        "###...#..#.",
        ".--..-#..#.",
        "....--...#.",
        "........-#.",
        ".......--..",
    ],
    "prism": [
        "...........",
        ".....3.....",
        "...2.3.4...",
        "...2.3.4...",
        ".1.2.3.4.5.",
        ".1.2.3.4.5.",
        ".1.2.3.4.5.",
        ".1.2.3.4.5.",
        "...2.3.4...",
        ".....3.....",
        "...........",
    ],
    "remux": [
        ".....+.....",
        "....+++....",
        "...++#++...",
        "..++###++..",
        ".++##+##++.",
        "++##+++#--+",
        ".--##+##--.",
        "..--###--..",
        "...--#--...",
        "....---....",
        ".....-.....",
    ],
    "disc": [
        "...+++++...",
        "..++###++..",
        ".+##++###+.",
        "+###++####+",
        "+###...###+",
        "+##..+..##+",
        "+###...###+",
        "-####--###-",
        ".-###--##-.",
        "..--###--..",
        "...-----...",
    ],
    "web": [
        "...+++++...",
        "..+#.+.++..",
        ".+#..+..#+.",
        "+#...+...#+",
        "+++++++++++",
        "+#...+...#+",
        "+#########-",
        "-#...-....-",
        ".-#..-...-.",
        "..--.-.---.",
        "...-----...",
    ],
    "tv": [
        "...........",
        ".+++++++++.",
        "+#########-",
        "+#+++++++#-",
        "+#+.....+#-",
        "+#+.....+#-",
        "+#+.....+#-",
        "+#########-",
        ".---------.",
        "...+++++...",
        "...........",
    ],
    "warn": [
        ".....+.....",
        "....+#+....",
        "...+#.#+...",
        "...+#.#+...",
        "..+#.+.++..",
        "..+#.+.++..",
        ".+#..+..#+.",
        ".+#.....#+.",
        "+#...+...#+",
        "+#########-",
        "-----------",
    ],
    "res": [
        "...........",
        ".+++++++++.",
        "+#########-",
        "+#++...++#-",
        "+#+.....+#-",
        "+#...++..#-",
        "+#+..++..#-",
        "+#++...++#-",
        "+#########-",
        ".---------.",
        "...........",
    ],
    "cube3d": [
        "....+++....",
        "..+++###+..",
        ".++#####++.",
        "+###+++###+",
        "+#.##+##.#+",
        "+#..#+#..#+",
        "+#...#...#+",
        "-##..#..##-",
        ".--##-##--.",
        "..---#---..",
        ".....-.....",
    ],
    "chip": [
        "...+.+.+...",
        "..+++++++..",
        ".+#######-.",
        "+##+++++##-",
        ".+#+###+#-.",
        "+##+###+##-",
        ".+#+###+#-.",
        "+##+++++##-",
        ".-#######-.",
        "..-------..",
        "...-.-.-...",
    ],
    "bit": [
        "...........",
        ".........+.",
        "........++.",
        "......+.++.",
        "......#.++.",
        "....+.#.++.",
        "....#.#.##.",
        "..+.#.#.##.",
        "..#.#.#.##.",
        ".-#.#.#.##.",
        ".-#.#.#.--.",
    ],
    "wave": [
        ".....+.....",
        ".....+.....",
        "...+.+.+...",
        "...+.+.+...",
        ".+.+.+.+.+.",
        ".#.#.#.#.#.",
        ".#.#.#.#.#.",
        "...#.#.#...",
        "...#.#.#...",
        ".....-.....",
        ".....-.....",
    ],
    "speaker": [
        "...........",
        ".....+...++",
        "....++....+",
        ".+++++..+.+",
        "+#####...#+",
        "+#####...#+",
        "+#####...#+",
        "-#####..-#-",
        ".-----....-",
        "....--...--",
        ".....-.....",
    ],
    "fps": [
        "...+++++...",
        "..+#####+..",
        ".+#.....#+.",
        "+#..++...#+",
        "+#..+++..#+",
        "+#..++++.#+",
        "+#..+++..#+",
        "-#..++...#-",
        ".-#.....#-.",
        "..-#####-..",
        "...-----...",
    ],
    "imax": [
        "...........",
        ".+++++++++.",
        "+#########-",
        "+---------+",
        "+#.......#-",
        "+#..+++..#-",
        "+#.......#-",
        "+---------+",
        "+#########-",
        ".---------.",
        "...........",
    ],
    "star": [
        ".....+.....",
        ".....+.....",
        "....+++....",
        "...++#++...",
        "..++###++..",
        "++++###++++",
        "..--###--..",
        "...--#--...",
        "....---....",
        ".....-.....",
        ".....-.....",
    ],
    "sp_nf": [
        "...........",
        "..++...++..",
        "..++...++..",
        "..+++..+#..",
        "..++++.+#..",
        "..+#+#++#..",
        "..+#.++++..",
        "..+#..+++..",
        "..+#...++..",
        "..--...--..",
        "...........",
    ],
    "sp_apple": [
        ".....++....",
        "....++.....",
        "..+++.+++..",
        ".+#######+.",
        "+########..",
        "+#######...",
        "+########..",
        "+#########+",
        ".+#######-.",
        "..---.---..",
        "...........",
    ],
    "sp_disney": [
        "........+..",
        ".......+++.",
        "....+++++..",
        "..+++...#..",
        ".++.....+..",
        "+#.........",
        "+..........",
        ".+..+++++..",
        "..++++++++.",
        "...........",
        "...........",
    ],
    "sp_max": [
        "...+++++...",
        "..+#####+..",
        ".+##...##+.",
        "+##..+..##+",
        "+#..+++..#+",
        "+#..###..#+",
        "+#..---..#+",
        "-##..-...#-",
        ".-##...##-.",
        "..-#####-..",
        "...-----...",
    ],
    "sp_prime": [
        "...........",
        "....+++....",
        "....###....",
        "....---....",
        "...........",
        ".+......++.",
        "..+....++#.",
        "...++++++#.",
        "....----...",
        "...........",
        "...........",
    ],
    "sp_bili": [
        "..+.....+..",
        "...+...+...",
        ".+++++++++.",
        "+#########-",
        "+#.......#-",
        "+#.+...+.#-",
        "+#.+...+.#-",
        "+#.......#-",
        "+#########-",
        ".---------.",
        "...........",
    ],
    "sp_play": [
        "...+++++...",
        "..+#####+..",
        ".+#.....#+.",
        "+#..++...#+",
        "+#..++++.#+",
        "+#..+++++#+",
        "+#..++++.#+",
        "-#..++...#-",
        ".-#.....#-.",
        "..-#####-..",
        "...-----...",
    ],
    "lang": [
        "...........",
        ".+++++++++.",
        "+#########-",
        "+#.+++++.#-",
        "+#.......#-",
        "+#.+++...#-",
        "+#########-",
        ".---+-----.",
        "...++......",
        "..+-.......",
        "...........",
    ],
    "sub": [
        "...........",
        ".+++++++++.",
        "+#########-",
        "+#.......#-",
        "+#.++.+..#-",
        "+#.......#-",
        "+#.+++++.#-",
        "+#.......#-",
        "+#########-",
        ".---------.",
        "...........",
    ],
}

PRISM_COLORS = {
    "1": hex_rgb("#38BDF8"),
    "2": hex_rgb("#34D399"),
    "3": hex_rgb("#FBBF24"),
    "4": hex_rgb("#FB923C"),
    "5": hex_rgb("#F43F5E"),
}

# ---------------------------------------------------------------------------
# Handcrafted Bold 6x9 Pixel Arcade Font (crisp, readable, iconic!)
# ---------------------------------------------------------------------------
FONT_6X9 = {
    "A": ["..##..", ".####.", "##..##", "##..##", "######", "######", "##..##", "##..##", "##..##"],
    "B": ["#####.", "######", "##..##", "##..##", "#####.", "##..##", "##..##", "######", "#####."],
    "C": [".####.", "######", "##..##", "##....", "##....", "##....", "##..##", "######", ".####."],
    "D": ["#####.", "######", "##..##", "##..##", "##..##", "##..##", "##..##", "######", "#####."],
    "E": ["######", "######", "##....", "##....", "#####.", "#####.", "##....", "######", "######"],
    "F": ["######", "######", "##....", "##....", "#####.", "#####.", "##....", "##....", "##...."],
    "G": [".####.", "######", "##..##", "##....", "##.###", "##.###", "##..##", "######", ".####."],
    "H": ["##..##", "##..##", "##..##", "##..##", "######", "######", "##..##", "##..##", "##..##"],
    "I": ["####", "####", ".##.", ".##.", ".##.", ".##.", ".##.", "####", "####"],
    "J": ["..####", "..####", "....##", "....##", "....##", "##..##", "##..##", "######", ".####."],
    "K": ["##..##", "##..##", "##.##.", "####..", "###...", "####..", "##.##.", "##..##", "##..##"],
    "L": ["##....", "##....", "##....", "##....", "##....", "##....", "##....", "######", "######"],
    "M": ["##...##", "###.###", "#######", "##.#.##", "##...##", "##...##", "##...##", "##...##", "##...##"],
    "N": ["##..##", "###.##", "######", "######", "##.###", "##..##", "##..##", "##..##", "##..##"],
    "O": [".####.", "######", "##..##", "##..##", "##..##", "##..##", "##..##", "######", ".####."],
    "P": ["#####.", "######", "##..##", "##..##", "######", "#####.", "##....", "##....", "##...."],
    "Q": [".####.", "######", "##..##", "##..##", "##..##", "##..##", "##.###", "######", ".###.#"],
    "R": ["#####.", "######", "##..##", "##..##", "######", "#####.", "##.##.", "##..##", "##..##"],
    "S": [".####.", "######", "##..##", "###...", ".####.", "...###", "##..##", "######", ".####."],
    "T": ["######", "######", "..##..", "..##..", "..##..", "..##..", "..##..", "..##..", "..##.."],
    "U": ["##..##", "##..##", "##..##", "##..##", "##..##", "##..##", "##..##", "######", ".####."],
    "V": ["##..##", "##..##", "##..##", "##..##", "##..##", "##..##", ".####.", ".####.", "..##.."],
    "W": ["##...##", "##...##", "##...##", "##...##", "##...##", "##.#.##", "#######", "###.###", "##...##"],
    "X": ["##..##", "##..##", ".####.", "..##..", "..##..", "..##..", ".####.", "##..##", "##..##"],
    "Y": ["##..##", "##..##", "##..##", ".####.", "..##..", "..##..", "..##..", "..##..", "..##.."],
    "Z": ["######", "######", "...##.", "..##..", "..##..", ".##...", "##....", "######", "######"],
    "p": ["......", "......", "#####.", "######", "##..##", "##..##", "######", "##....", "##...."],
    "0": [".####.", "######", "##.###", "######", "######", "###.##", "##..##", "######", ".####."],
    "1": ["..##.", ".###.", "####.", "..##.", "..##.", "..##.", "..##.", "#####", "#####"],
    "2": [".####.", "######", "##..##", "...##.", "..##..", ".##...", "##....", "######", "######"],
    "3": [".####.", "######", "##..##", "...##.", "..###.", "...##.", "##..##", "######", ".####."],
    "4": ["...##.", "..###.", ".####.", "##.##.", "##.##.", "######", "######", "...##.", "...##."],
    "5": ["######", "######", "##....", "#####.", "######", "....##", "##..##", "######", ".####."],
    "6": [".####.", "######", "##....", "#####.", "######", "##..##", "##..##", "######", ".####."],
    "7": ["######", "######", "...##.", "...##.", "..##..", "..##..", ".##...", ".##...", ".##..."],
    "8": [".####.", "######", "##..##", ".####.", ".####.", "##..##", "##..##", "######", ".####."],
    "9": [".####.", "######", "##..##", "##..##", "######", ".#####", "....##", "######", ".####."],
    "+": [".....", ".....", "..#..", "..#..", "#####", "..#..", "..#..", ".....", "....."],
    "-": ["....", "....", "....", "....", "####", "....", "....", "....", "...."],
    ".": ["..", "..", "..", "..", "..", "..", "..", "##", "##"],
    ":": ["..", "..", "##", "##", "..", "##", "##", "..", ".."],
    "/": ["....#", "...##", "...#.", "..##.", "..#..", ".##..", ".#...", "##...", "#...."],
    "'": ["##", "##", ".#", "..", "..", "..", "..", "..", ".."],
    "·": ["..", "..", "..", "##", "##", "..", "..", "..", ".."],
    " ": ["...", "...", "...", "...", "...", "...", "...", "...", "..."],
}

# Compact 4x6 Mini Pixel Font for secondary sub-tags (UHD, TRUEHD, H.265, FPS, etc.)
FONT_4X6 = {
    "A": [".##.", "#..#", "####", "#..#", "#..#", "#..#"],
    "B": ["###.", "#..#", "###.", "#..#", "#..#", "###."],
    "C": [".###", "#...", "#...", "#...", "#...", ".###"],
    "D": ["###.", "#..#", "#..#", "#..#", "#..#", "###."],
    "E": ["####", "#...", "###.", "#...", "#...", "####"],
    "F": ["####", "#...", "###.", "#...", "#...", "#..."],
    "G": [".###", "#...", "#.##", "#..#", "#..#", ".###"],
    "H": ["#..#", "#..#", "####", "#..#", "#..#", "#..#"],
    "I": ["###", ".#.", ".#.", ".#.", ".#.", "###"],
    "J": ["..##", "...#", "...#", "#..#", "#..#", ".##."],
    "K": ["#..#", "#.#.", "##..", "#.#.", "#..#", "#..#"],
    "L": ["#...", "#...", "#...", "#...", "#...", "####"],
    "M": ["#...#", "##.##", "#.#.#", "#...#", "#...#", "#...#"],
    "N": ["#..#", "##.#", "####", "#.##", "#..#", "#..#"],
    "O": [".##.", "#..#", "#..#", "#..#", "#..#", ".##."],
    "P": ["###.", "#..#", "###.", "#...", "#...", "#..."],
    "Q": [".##.", "#..#", "#..#", "#.##", ".###", "...#"],
    "R": ["###.", "#..#", "###.", "#.#.", "#..#", "#..#"],
    "S": [".###", "#...", ".##.", "...#", "#..#", ".##."],
    "T": ["###", ".#.", ".#.", ".#.", ".#.", ".#."],
    "U": ["#..#", "#..#", "#..#", "#..#", "#..#", ".##."],
    "V": ["#..#", "#..#", "#..#", "#..#", ".##.", ".##."],
    "W": ["#...#", "#...#", "#...#", "#.#.#", "##.##", "#...#"],
    "X": ["#..#", "#..#", ".##.", ".##.", "#..#", "#..#"],
    "Y": ["#..#", "#..#", ".##.", ".#..", ".#..", ".#.."],
    "Z": ["####", "..#.", ".#..", ".#..", "#...", "####"],
    "0": [".##.", "#.##", "##.#", "#..#", "#..#", ".##."],
    "1": [".#.", "##.", ".#.", ".#.", ".#.", "###"],
    "2": ["###.", "...#", ".##.", "#...", "#...", "####"],
    "3": ["###.", "...#", ".##.", "...#", "...#", "###."],
    "4": ["#..#", "#..#", "####", "...#", "...#", "...#"],
    "5": ["####", "#...", "###.", "...#", "...#", "###."],
    "6": [".###", "#...", "###.", "#..#", "#..#", ".##."],
    "7": ["####", "...#", "..#.", ".#..", ".#..", ".#.."],
    "8": [".##.", "#..#", ".##.", "#..#", "#..#", ".##."],
    "9": [".##.", "#..#", ".###", "...#", "...#", "###."],
    "+": ["...", ".#.", "###", ".#.", "...", "..."],
    "-": ["...", "...", "###", "...", "...", "..."],
    ".": [".", ".", ".", ".", ".", "#"],
    " ": ["..", "..", "..", "..", "..", ".."],
}

SIMSUN_FONT = ImageFont.truetype(r"C:\Windows\Fonts\simsun.ttc", 12)


def render_cjk_bitmap(text: str):
    """Renders crisp 1-bit pixel bitmap for Chinese characters using SimSun's embedded 12px bitmap."""
    tmp = Image.new("L", (len(text) * 14 + 4, 14), 0)
    d = ImageDraw.Draw(tmp)
    # Disable antialiasing via '1' mode image!
    im1 = Image.new("1", (len(text) * 14 + 4, 14), 0)
    d1 = ImageDraw.Draw(im1)
    d1.text((0, 1), text, fill=1, font=SIMSUN_FONT)
    bbox = im1.getbbox()
    if not bbox:
        return Image.new("1", (12, 12), 0)
    cropped = im1.crop((bbox[0], 0, bbox[2], 14))
    return cropped


def measure_pixel_text(text: str, font_dict: dict, tracking: int = 1) -> int:
    if has_cjk(text):
        return render_cjk_bitmap(text).width
    w = 0
    for i, ch in enumerate(text):
        g = font_dict.get(ch) or font_dict.get(ch.upper()) or font_dict[" "]
        w += len(g[0])
        if i < len(text) - 1:
            w += tracking
    return w


def draw_pixel_text(px, x0: int, y0: int, text: str, font_dict: dict, top_rgb, bot_rgb, shadow_rgb=(7, 9, 15), tracking: int = 1):
    if has_cjk(text):
        bm = render_cjk_bitmap(text)
        bw, bh = bm.size
        # Shadow pass
        for yy in range(bh):
            for xx in range(bw):
                if bm.getpixel((xx, yy)):
                    px[x0 + xx + 1, y0 + yy + 1] = rgba(shadow_rgb)
        # Main pass with subtle 2-tone top/bottom shading
        for yy in range(bh):
            col = top_rgb if yy < bh // 2 else bot_rgb
            for xx in range(bw):
                if bm.getpixel((xx, yy)):
                    px[x0 + xx, y0 + yy] = rgba(col)
        return bw

    cx = x0
    for i, ch in enumerate(text):
        g = font_dict.get(ch) or font_dict.get(ch.upper()) or font_dict[" "]
        gh = len(g)
        gw = len(g[0])
        # Shadow pass
        for yy, row in enumerate(g):
            for xx, c in enumerate(row):
                if c == "#":
                    px[cx + xx + 1, y0 + yy + 1] = rgba(shadow_rgb)
        # Main pass
        for yy, row in enumerate(g):
            col = top_rgb if yy < (gh + 1) // 2 else bot_rgb
            for xx, c in enumerate(row):
                if c == "#":
                    px[cx + xx, y0 + yy] = rgba(col)
        cx += gw + (tracking if i < len(text) - 1 else 0)
    return cx - x0


def draw_sprite(px, x0: int, y0: int, sprite_key: str, accent_rgb, accent2_rgb):
    grid = SPRITES.get(sprite_key, SPRITES["star"])
    hi = lighten(accent_rgb, 0.45)
    lo = darken(accent2_rgb, 0.25)
    sh = (7, 9, 15)
    # Shadow
    for yy, row in enumerate(grid):
        for xx, ch in enumerate(row):
            if ch != ".":
                px[x0 + xx + 1, y0 + yy + 1] = rgba(sh, 210)
    # Main sprite pixels
    for yy, row in enumerate(grid):
        for xx, ch in enumerate(row):
            if ch == ".":
                continue
            elif ch in PRISM_COLORS:
                col = PRISM_COLORS[ch]
            elif ch == "+":
                col = hi
            elif ch == "-":
                col = lo
            else:
                col = accent_rgb
            px[x0 + xx, y0 + yy] = rgba(col)


def build_pixel_badge(badge: dict):
    label = badge["label"]
    sub = badge.get("sub", "")
    accent_rgb = hex_rgb(badge["accent"])
    accent2_rgb = hex_rgb(badge["accent2"])
    tier = badge.get("tier", "accent")
    icon_key = badge["icon"]

    # Measure text widths on the 32px logical pixel grid
    main_is_cjk = has_cjk(label)
    sub_is_cjk = has_cjk(sub) if sub else False

    main_w = measure_pixel_text(label, FONT_6X9, tracking=1)
    sub_w = measure_pixel_text(sub, FONT_4X6, tracking=1) if sub else 0

    # Layout horizontal geometry (in logical pixels)
    pad_outer = 2
    bay_w = 17  # left icon chamber width
    text_pad_l = 5
    text_pad_r = 6
    sub_gap = 5 if sub else 0
    sub_pill_pad = 3 if sub else 0
    sub_total_w = (sub_gap + sub_w + sub_pill_pad * 2) if sub else 0

    box_w = 2 + bay_w + 1 + text_pad_l + main_w + sub_total_w + text_pad_r + 2
    canvas_w = pad_outer * 2 + box_w

    img = Image.new("RGBA", (canvas_w, LOGICAL_H), (0, 0, 0, 0))
    px = img.load()

    # Vertical badge box: y = 3..27 (25px tall), leaving 3px top & 4px bottom (for 2px pixel drop shadow)
    x1 = pad_outer
    x2 = canvas_w - pad_outer - 1
    y1 = 3
    y2 = 27

    outline = (6, 8, 14, 255)
    shadow = (0, 0, 0, 140)
    bevel_hi = rgba(lighten(accent_rgb, 0.35))
    bevel_mid = rgba(accent_rgb)
    bevel_lo = rgba(darken(accent_rgb, 0.42))
    bay_bg = rgba(mix((18, 22, 34), accent_rgb, 0.16))
    bay_bg_hi = rgba(mix((26, 31, 46), accent_rgb, 0.24))
    body_bg = (16, 19, 30, 246)
    body_top = (25, 30, 45, 248)
    body_bot = (11, 13, 21, 250)

    def in_chamfer(x, y):
        # 2-pixel stepped arcade corner chamfer
        dx = min(x - x1, x2 - x)
        dy = min(y - y1, y2 - y)
        return (dx + dy) < 2

    # 1. Drop shadow (+0, +2)
    for y in range(y1, y2 + 1):
        for x in range(x1, x2 + 1):
            if not in_chamfer(x, y):
                if y + 2 < LOGICAL_H:
                    px[x, y + 2] = shadow

    # 2. Fill outer pixel outline + interior
    sep_x = x1 + 2 + bay_w
    for y in range(y1, y2 + 1):
        for x in range(x1, x2 + 1):
            if in_chamfer(x, y):
                continue
            dx = min(x - x1, x2 - x)
            dy = min(y - y1, y2 - y)
            # Outer 1px black pixel outline
            if dx == 0 or dy == 0 or (dx + dy) == 2:
                px[x, y] = outline
                continue
            # Inner 1px semantic bevel border
            if y == y1 + 1 or x == x1 + 1 or (x == x1 + 2 and y == y1 + 2):
                px[x, y] = bevel_hi
                continue
            if y == y2 - 1 or x == x2 - 1 or (x == x2 - 2 and y == y2 - 2):
                px[x, y] = bevel_lo
                continue
            if (x == x2 - 2 and y == y1 + 2) or (x == x1 + 2 and y == y2 - 2):
                px[x, y] = bevel_mid
                continue

            # Vertical divider between sprite bay and text bay
            if x == sep_x:
                px[x, y] = rgba(darken(accent_rgb, 0.55)) if y % 2 == 0 else rgba(darken(accent_rgb, 0.35))
                continue

            # Left sprite chamber fill (with subtle retro dither at top)
            if x < sep_x:
                if y <= y1 + 4 and (x + y) % 2 == 0:
                    px[x, y] = bay_bg_hi
                else:
                    px[x, y] = bay_bg
            else:
                # Right text bay fill (CRT stepped top sheen + bottom recess)
                if y == y1 + 2 or (y == y1 + 3 and (x + y) % 2 == 0):
                    px[x, y] = body_top
                elif y >= y2 - 3:
                    px[x, y] = body_bot
                else:
                    px[x, y] = body_bg

    # 3. Draw 11x11 pixel sprite centered in left bay
    sprite_x = x1 + 2 + (bay_w - 11) // 2
    sprite_y = y1 + (y2 - y1 + 1 - 11) // 2
    draw_sprite(px, sprite_x, sprite_y, icon_key, accent_rgb, accent2_rgb)

    # 4. Draw main label pixel text
    if tier == "gold":
        txt_top = (255, 250, 224)
        txt_bot = (245, 196, 81)
    elif tier == "warn":
        txt_top = (255, 232, 236)
        txt_bot = (251, 113, 133)
    else:
        txt_top = (255, 255, 255)
        txt_bot = (206, 218, 234)

    tx = sep_x + 1 + text_pad_l
    ty = (y1 + 6) if main_is_cjk else (y1 + 8)
    draw_pixel_text(px, tx, ty, label, FONT_6X9, txt_top, txt_bot, tracking=1)

    # 5. Draw optional recessed sub-tag pill
    if sub:
        sx = tx + main_w + sub_gap
        pill_w = sub_w + sub_pill_pad * 2
        py1 = (y1 + 5) if sub_is_cjk else (y1 + 7)
        py2 = (y2 - 5) if sub_is_cjk else (y2 - 7)
        pill_bg = rgba(mix((14, 17, 26), accent_rgb, 0.22))
        pill_bd = rgba(mix((20, 24, 38), accent_rgb, 0.65))
        for yy in range(py1, py2 + 1):
            for xx in range(sx, sx + pill_w):
                if yy in (py1, py2) or xx in (sx, sx + pill_w - 1):
                    # Chamfered micro corner
                    if (yy in (py1, py2)) and (xx in (sx, sx + pill_w - 1)):
                        continue
                    px[xx, yy] = pill_bd
                else:
                    px[xx, yy] = pill_bg
        sub_y = (py1 + 1) if sub_is_cjk else (py1 + 3)
        sub_top = lighten(accent_rgb, 0.45)
        sub_bot = accent_rgb
        draw_pixel_text(px, sx + sub_pill_pad, sub_y, sub, FONT_4X6, sub_top, sub_bot, tracking=1)

    # Upscale 4x with crisp nearest-neighbor
    img_4x = img.resize((canvas_w * SCALE, LOGICAL_H * SCALE), Image.NEAREST)
    return img, img_4x


def pixel_image_to_svg(img: Image.Image, scale: int = SCALE) -> str:
    """Converts the logical pixel RGBA image into run-length-merged pure crispEdges SVG."""
    w, h = img.size
    px = img.load()
    rects = []
    for y in range(h):
        x = 0
        while x < w:
            r, g, b, a = px[x, y]
            if a == 0:
                x += 1
                continue
            x_start = x
            while x < w and px[x, y] == (r, g, b, a):
                x += 1
            run_w = x - x_start
            hex_c = f"#{r:02X}{g:02X}{b:02X}"
            op = f' fill-opacity="{a/255:.2f}"' if a < 255 else ""
            rects.append(f'<rect x="{x_start*scale}" y="{y*scale}" width="{run_w*scale}" height="{scale}" fill="{hex_c}"{op}/>')
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w*scale}" height="{h*scale}" '
        f'viewBox="0 0 {w*scale} {h*scale}" shape-rendering="crispEdges">'
        + "".join(rects)
        + "</svg>"
    )


def render_pixel_pack():
    png_dir = ROOT / "assets" / "png" / "pixel-retro"
    svg_dir = ROOT / "assets" / "svg" / "pixel-retro"
    png_dir.mkdir(parents=True, exist_ok=True)
    svg_dir.mkdir(parents=True, exist_ok=True)

    widths = {}
    for b in BADGES:
        low, hi = build_pixel_badge(b)
        hi.save(png_dir / f"{b['id']}.png", optimize=True)
        (svg_dir / f"{b['id']}.svg").write_text(pixel_image_to_svg(low), encoding="utf-8")
        widths[b["id"]] = hi.width

    # Update dimensions.json
    dim_path = ROOT / "assets" / "dimensions.json"
    dims = json.loads(dim_path.read_text(encoding="utf-8")) if dim_path.exists() else {}
    dims["pixel-retro"] = widths
    dim_path.write_text(json.dumps(dims, indent=2), encoding="utf-8")
    print(f"Done pixel-retro: {len(BADGES)} crisp 128px pixel-art PNGs + {len(BADGES)} pure pixel SVGs!")


if __name__ == "__main__":
    render_pixel_pack()
