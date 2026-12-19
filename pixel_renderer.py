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
    "file": [
        ".++++++....",
        "+#####++...",
        "+#....++#..",
        "+#.....++#.",
        "+#..++..##-",
        "+#..+++.##-",
        "+#..++++##-",
        "+#..+++.##-",
        "+#..++..##-",
        "+#########-",
        ".---------.",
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


def add_pixel_outline_and_shadow(img: Image.Image, outline_rgba=(7, 9, 16, 255), shadow_rgba=(0, 0, 0, 175)):
    """Adds a crisp 1px retro arcade dark pixel contour around EVERY sprite/letter + 1px bottom-right drop shadow!"""
    w, h = img.size
    src = img.load()
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    dst = out.load()

    # Pass 1: pixel drop shadow (+1, +2)
    for y in range(h):
        for x in range(w):
            if src[x, y][3] > 0:
                if x + 1 < w and y + 2 < h:
                    dst[x + 1, y + 2] = shadow_rgba
                if x + 2 < w and y + 2 < h:
                    dst[x + 2, y + 2] = shadow_rgba

    # Pass 2: 8-neighbor crisp 1px arcade contour outline
    for y in range(h):
        for x in range(w):
            if src[x, y][3] > 0:
                for dy in (-1, 0, 1):
                    for dx in (-1, 0, 1):
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < w and 0 <= ny < h and src[nx, ny][3] == 0:
                            dst[nx, ny] = outline_rgba

    # Pass 3: copy crisp foreground artwork on top
    for y in range(h):
        for x in range(w):
            if src[x, y][3] > 0:
                dst[x, y] = src[x, y]
    return out


def build_pixel_badge(badge: dict):
    """
    Frameless 16-bit Arcade Floating Pixel Art!
    ZERO rectangular box — pure floating pixel sprites + bold 2-tone arcade pixel typography
    with crisp 1px dark arcade contour outline & drop shadow, scaled up to fill 92% of 128px height!
    """
    label = badge["label"]
    sub = badge.get("sub", "")
    accent_rgb = hex_rgb(badge["accent"])
    accent2_rgb = hex_rgb(badge["accent2"])
    tier = badge.get("tier", "accent")
    icon_key = badge["icon"]

    main_is_cjk = has_cjk(label)
    sub_is_cjk = has_cjk(sub) if sub else False

    # Use a compact 16px-tall logical pixel canvas -> 8x nearest-neighbor upscale -> 128px exact height!
    # Wait: 16px logical height at 8x makes EVERY pixel HUGE, chunky, bold, readable & true retro 8/16-bit!
    # For stacked/CJK badges, 18px-20px logical height scaled cleanly to 128px gives super lush 16-bit detail!
    LH = 18
    main_w = measure_pixel_text(label, FONT_6X9, tracking=1)
    sub_w = measure_pixel_text(sub, FONT_4X6, tracking=1) if sub else 0

    pad_x = 2
    sprite_w = 11
    gap_icon = 3
    gap_sub = 3 if sub else 0

    # If resolution or fps or has short sub, stack sub neatly OR place cleanly beside without any box!
    stack_sub = bool(sub) and (not sub_is_cjk) and (not main_is_cjk) and (badge["group"] in ("gr", "gdv") or len(label) <= 6)
    if stack_sub:
        LH = 20
        text_block_w = max(main_w, sub_w)
        canvas_w = pad_x * 2 + sprite_w + gap_icon + text_block_w + 2
    else:
        LH = 18 if (main_is_cjk or sub_is_cjk) else 16
        canvas_w = pad_x * 2 + sprite_w + gap_icon + main_w + (gap_sub + sub_w if sub else 0) + 2

    raw = Image.new("RGBA", (canvas_w, LH), (0, 0, 0, 0))
    px = raw.load()

    # 1. Draw crisp 11x11 pixel sprite (no shadow yet — global arcade outline pass handles it!)
    sprite_y = (LH - 11) // 2
    grid = SPRITES.get(icon_key, SPRITES["star"])
    hi = lighten(accent_rgb, 0.45)
    lo = darken(accent2_rgb, 0.25)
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
            px[pad_x + xx, sprite_y + yy] = rgba(col)

    # 2. Text color palette (vibrant 16-bit 2-tone vertical shading!)
    if tier == "gold":
        txt_top = (255, 252, 224)
        txt_bot = (245, 196, 81)
    elif tier == "prism":
        txt_top = (255, 255, 255)
        txt_bot = lighten(accent_rgb, 0.35)
    elif tier == "warn":
        txt_top = (255, 232, 236)
        txt_bot = (251, 113, 133)
    else:
        txt_top = (255, 255, 255)
        txt_bot = (205, 220, 240)

    def draw_raw_text(x0, y0, txt, fdict, t_rgb, b_rgb):
        if has_cjk(txt):
            bm = render_cjk_bitmap(txt)
            bw, bh = bm.size
            for yy in range(bh):
                col = t_rgb if yy < bh // 2 else b_rgb
                for xx in range(bw):
                    if bm.getpixel((xx, yy)) and 0 <= x0 + xx < canvas_w and 0 <= y0 + yy < LH:
                        px[x0 + xx, y0 + yy] = rgba(col)
            return bw
        cx = x0
        for i, ch in enumerate(txt):
            g = fdict.get(ch) or fdict.get(ch.upper()) or fdict[" "]
            gh, gw = len(g), len(g[0])
            for yy, row in enumerate(g):
                col = t_rgb if yy < (gh + 1) // 2 else b_rgb
                for xx, c in enumerate(row):
                    if c == "#" and 0 <= cx + xx < canvas_w and 0 <= y0 + yy < LH:
                        px[cx + xx, y0 + yy] = rgba(col)
            cx += gw + (1 if i < len(txt) - 1 else 0)
        return cx - x0

    tx = pad_x + sprite_w + gap_icon
    if stack_sub:
        draw_raw_text(tx, 1, label, FONT_6X9, txt_top, txt_bot)
        draw_raw_text(tx, 12, sub, FONT_4X6, lighten(accent_rgb, 0.45), accent_rgb)
    else:
        ty = (LH - 13) // 2 if main_is_cjk else (LH - 9) // 2
        draw_raw_text(tx, ty, label, FONT_6X9, txt_top, txt_bot)
        if sub:
            sx = tx + main_w + gap_sub
            sy = (LH - 13) // 2 if sub_is_cjk else (LH - 6) // 2 + 1
            draw_raw_text(sx, sy, sub, FONT_4X6, lighten(accent_rgb, 0.45), accent_rgb)

    # 3. Wrap EVERY floating pixel element in crisp 1px arcade contour + drop shadow!
    outlined = add_pixel_outline_and_shadow(raw)

    # 4. Tight crop + nearest-neighbor integer/crisp upscale to exact 128px height!
    bbox = outlined.getbbox()
    if bbox:
        outlined = outlined.crop((max(0, bbox[0] - 1), max(0, bbox[1] - 1), min(outlined.width, bbox[2] + 1), min(outlined.height, bbox[3] + 1)))

    # Scale with Image.NEAREST so every single pixel remains a razor-sharp chunky arcade square!
    target_h = 128
    pad_y = 4
    inner_h = target_h - pad_y * 2
    scale_f = inner_h / outlined.height
    new_w = max(1, int(round(outlined.width * scale_f)))
    hi_core = outlined.resize((new_w, inner_h), Image.NEAREST)
    hi = Image.new("RGBA", (new_w + 8, target_h), (0, 0, 0, 0))
    hi.paste(hi_core, (4, pad_y), hi_core)
    return outlined, hi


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


def render_pixel_pack(only_group: str = None):
    png_dir = ROOT / "assets" / "png" / "pixel-retro"
    svg_dir = ROOT / "assets" / "svg" / "pixel-retro"
    png_dir.mkdir(parents=True, exist_ok=True)
    svg_dir.mkdir(parents=True, exist_ok=True)

    dim_path = ROOT / "assets" / "dimensions.json"
    dims = json.loads(dim_path.read_text(encoding="utf-8")) if dim_path.exists() else {}
    widths = dims.get("pixel-retro", {}) if only_group else {}
    targets = [b for b in BADGES if (not only_group or b["group"] == only_group)]

    for b in targets:
        low, hi = build_pixel_badge(b)
        hi.save(png_dir / f"{b['id']}.png", optimize=True)
        (svg_dir / f"{b['id']}.svg").write_text(pixel_image_to_svg(low), encoding="utf-8")
        widths[b["id"]] = hi.width

    dims["pixel-retro"] = widths
    dim_path.write_text(json.dumps(dims, indent=2), encoding="utf-8")
    print(f"Done pixel-retro: {len(targets)} crisp 128px pixel-art PNGs + {len(targets)} pure pixel SVGs!")


if __name__ == "__main__":
    import sys
    grp = sys.argv[2] if len(sys.argv) >= 3 and sys.argv[1] == "--group" else None
    render_pixel_pack(grp)
