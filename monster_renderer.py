"""
CineBadges — Theme #7: Monster Comic v3 (灵魂歪扭手写体 · 经典 Logo 怪兽化 · Signature 克制高级配色)
Three strict art-direction pillars:
  1. Authentic Image-2 (`font41`–`font82`) Crooked Angular Wire/Marker Typography:
     - Sharp jagged elbows, kinked stems, slightly overshooting brush-pen joints,
       alternating wild tilts & bouncing baselines, PLUS multiple hand-drawn variants
       for common letters so repeated letters in the same word NEVER look cloned!
  2. Signature-Grade Harmonious Brand & Semantic Palette:
     - Zero clown-rainbow chaos! Every badge stays within its authentic cinema/brand
       2-color harmony (Cinema Gold for 4K/IMAX, Dolby Crisp White + Violet, DTS Amber,
       Blu-ray Sapphire, Netflix Crimson, Bilibili Pink, ViuTV White + Blue/Amber,
       Prime Cyan, YouTube Red, iQIYI Green, etc.).
  3. Bespoke Monsterized Classic Logos:
     - Instead of generic filler mascots, the actual iconic logos (Dolby Double-D,
       HDR Spectral Ribbon, DTS Acoustic Rings, Blu-ray Disc, REMUX Diamond, Bilibili TV,
       Netflix N, Disney+ Star Arc, Prime Smile Arrow, YouTube Play Tooth, ViuTV Eyeball-i,
       Youku >< Wink, TVB RGB Bars, Max/HBO O-Eye, Apple TV+ Bite, Codec Bug-Chip,
       CC Subtitle Bubble) are themselves transformed into cheeky hand-inked monsters!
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
INK = "#07090F"

# ---------------------------------------------------------------------------
# Authentic Image-2 (`font41`–`font82`) Jagged Crooked Hand-Inked Stroke Font!
# Each char maps to a LIST of 1–3 slightly different wild crooked variants:
#   (advance_w, [svg_path_d, ...])
# Notice the authentic traits straight from font41..font82:
#   - Kinked mid-stems (no straight boring verticals!)
#   - Overshooting crossed joints (like fierce black-marker sketches!)
#   - Sharp jagged angular bowls (crooked pentagons/hexagons, NEVER smooth circles!)
# ---------------------------------------------------------------------------
CROOKED_VARIANTS = {
    "A": [
        (42, ["M 5 55 L 17 26 L 23 5 L 30 31 L 39 54", "M 8 38 L 22 33 L 38 35"]),
        (42, ["M 7 54 L 19 8 L 25 14 L 36 55", "M 10 34 L 35 39"]),
    ],
    "B": [
        (40, ["M 9 56 L 12 29 L 10 6", "M 7 10 L 29 7 L 35 19 L 21 30 L 37 38 L 30 53 L 7 52"]),
    ],
    "C": [
        (38, ["M 35 15 L 22 6 L 9 19 L 11 38 L 7 47 L 20 55 L 36 45"]),
    ],
    "D": [
        (42, ["M 10 56 L 8 30 L 12 6", "M 7 10 L 28 11 L 38 25 L 33 45 L 18 54 L 6 52"]),
        (42, ["M 11 55 L 10 7", "M 8 11 L 31 8 L 36 29 L 26 53 L 8 51"]),
    ],
    "E": [
        (38, ["M 35 8 L 11 11 L 13 31 L 8 53 L 36 49", "M 8 31 L 31 27"]),
        (38, ["M 34 11 L 9 8 L 11 54 L 35 51", "M 10 29 L 29 33"]),
    ],
    "F": [
        (36, ["M 35 8 L 11 11 L 13 30 L 9 55", "M 7 31 L 30 27"]),
    ],
    "G": [
        (42, ["M 35 15 L 20 6 L 8 20 L 10 44 L 22 55 L 36 47 L 35 29 L 21 32"]),
    ],
    "H": [
        (42, ["M 10 6 L 12 31 L 8 55", "M 34 8 L 32 33 L 36 54", "M 6 33 L 23 28 L 38 30"]),
    ],
    "I": [
        (24, ["M 5 11 L 20 7", "M 13 6 L 10 31 L 13 55", "M 5 54 L 20 50"]),
        (24, ["M 6 9 L 19 12", "M 11 8 L 14 33 L 10 54", "M 6 51 L 20 54"]),
    ],
    "J": [
        (34, ["M 26 7 L 28 38 L 22 54 L 11 52 L 6 41"]),
    ],
    "K": [
        (42, ["M 10 6 L 12 30 L 9 55", "M 36 8 L 20 24 L 8 33 L 24 41 L 37 54"]),
    ],
    "L": [
        (36, ["M 12 6 L 9 32 L 10 53 L 35 49"]),
        (36, ["M 10 8 L 13 52 L 34 54"]),
    ],
    "M": [
        # Directly echoing font47 & font48!
        (50, ["M 6 55 L 11 8 L 23 41 L 34 7 L 40 31 L 45 54"]),
        (50, ["M 8 54 L 9 10 L 25 36 L 37 9 L 43 55"]),
    ],
    "N": [
        # Directly echoing font41, font42 & font44!
        (44, ["M 9 55 L 11 7 L 23 30 L 34 53 L 37 6"]),
        (44, ["M 8 53 L 13 9 L 33 50 L 35 8"]),
    ],
    "O": [
        # Directly echoing font49!
        (42, ["M 21 6 L 35 14 L 38 34 L 27 54 L 12 49 L 7 25 L 19 8"]),
        (42, ["M 18 7 L 36 16 L 33 44 L 20 55 L 8 42 L 11 16 L 23 6"]),
    ],
    "P": [
        # Directly echoing font50 & font51!
        (40, ["M 11 56 L 9 31 L 12 6", "M 7 11 L 32 8 L 36 24 L 22 34 L 8 29"]),
        (40, ["M 10 55 L 12 8 L 34 12 L 31 27 L 8 31"]),
    ],
    "Q": [
        # Directly echoing font63!
        (44, ["M 20 7 L 35 15 L 36 37 L 24 53 L 9 46 L 8 22 L 21 7", "M 24 36 L 40 56"]),
    ],
    "R": [
        # Directly echoing font53, font55 & font61!
        (42, ["M 10 55 L 12 7", "M 7 11 L 32 9 L 36 22 L 21 32 L 8 29", "M 19 29 L 37 54"]),
        (42, ["M 11 54 L 9 8 L 31 11 L 34 25 L 11 30", "M 22 28 L 34 45 L 38 55"]),
    ],
    "S": [
        # Directly echoing font57 & font60!
        (38, ["M 34 11 L 16 7 L 8 20 L 17 31 L 34 36 L 28 51 L 12 54 L 6 44"]),
        (38, ["M 32 13 L 19 6 L 10 17 L 32 37 L 25 53 L 8 49"]),
    ],
    "T": [
        # Directly echoing font64!
        (38, ["M 5 12 L 22 9 L 36 7", "M 21 8 L 19 32 L 21 55"]),
        (38, ["M 6 9 L 35 12", "M 20 9 L 17 55"]),
    ],
    "U": [
        # Directly echoing font66 & font69!
        (42, ["M 8 8 L 12 45 L 24 54 L 35 44 L 34 6"]),
        (42, ["M 10 7 L 9 42 L 21 55 L 33 48 L 36 9"]),
    ],
    "V": [
        # Directly echoing font67 & font68!
        (42, ["M 6 9 L 16 33 L 22 54 L 30 28 L 37 7"]),
        (42, ["M 8 7 L 21 53 L 35 9"]),
    ],
    "W": [
        # Directly echoing font70, font73 & font74!
        (52, ["M 6 8 L 14 54 L 26 23 L 36 53 L 47 7"]),
        (52, ["M 7 10 L 16 53 L 27 26 L 38 54 L 46 9"]),
    ],
    "X": [
        # Directly echoing font75!
        (42, ["M 7 9 L 22 30 L 37 54", "M 36 8 L 19 33 L 6 53"]),
    ],
    "Y": [
        # Directly echoing font78 & font82!
        (40, ["M 6 8 L 21 31 L 36 7", "M 21 30 L 18 44 L 20 55"]),
        (40, ["M 8 7 L 20 33 L 34 9", "M 20 31 L 17 55"]),
    ],
    "Z": [
        (38, ["M 6 12 L 35 7 L 21 31 L 7 52 L 36 49"]),
    ],
    "0": [
        (40, ["M 19 6 L 34 15 L 35 42 L 22 55 L 9 45 L 7 18 L 20 7", "M 13 40 L 29 19"]),
    ],
    "1": [
        (28, ["M 8 19 L 20 6 L 18 32 L 19 54", "M 7 54 L 26 51"]),
    ],
    "2": [
        (38, ["M 7 19 L 19 7 L 34 14 L 31 28 L 8 53 L 36 50"]),
    ],
    "3": [
        (38, ["M 8 12 L 27 7 L 35 18 L 18 29 L 35 38 L 28 53 L 8 50"]),
    ],
    "4": [
        (42, ["M 29 55 L 31 6 L 6 38 L 38 33"]),
    ],
    "5": [
        (38, ["M 34 8 L 11 9 L 9 30 L 28 26 L 36 39 L 27 53 L 8 50"]),
    ],
    "6": [
        (40, ["M 32 8 L 16 11 L 8 29 L 10 48 L 23 55 L 35 43 L 31 30 L 11 32"]),
    ],
    "7": [
        (38, ["M 6 11 L 36 7 L 25 32 L 14 55"]),
    ],
    "8": [
        (40, ["M 19 6 L 33 13 L 29 27 L 13 30 L 8 17 L 20 7", "M 14 29 L 34 36 L 32 50 L 19 55 L 8 46 L 10 34"]),
    ],
    "9": [
        (40, ["M 11 52 L 27 52 L 35 33 L 32 12 L 19 6 L 8 16 L 11 30 L 32 28"]),
    ],
    "+": [(34, ["M 18 14 L 16 46", "M 4 32 L 31 28"])],
    "-": [(26, ["M 4 32 L 23 28"])],
    ":": [(18, ["M 8 18 L 11 22", "M 7 41 L 11 45"])],
    ".": [(16, ["M 6 47 L 10 51"])],
    "/": [(28, ["M 23 6 L 5 55"])],
    "&": [(42, ["M 34 50 L 11 24 L 16 9 L 29 11 L 25 24 L 8 39 L 15 53 L 30 48 L 37 33"])],
    "'": [(14, ["M 8 8 L 5 21"])],
    " ": [(22, [])],
}


def has_cjk(text: str) -> bool:
    return any("\u4e00" <= ch <= "\u9fff" for ch in text)


def _seed_hash(key: str, idx: int) -> int:
    return hashlib.md5(f"{key}:{idx}".encode("utf-8")).digest()[0]


def _seed_f(key: str, idx: int) -> float:
    return (_seed_hash(key, idx) / 255.0) * 2.0 - 1.0


def _eye(cx, cy, r=6.0, px=1.2, py=0.0):
    pr = max(2.0, r * 0.44)
    return (
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFFFFF" stroke="{INK}" stroke-width="3"/>'
        f'<circle cx="{cx + px:.1f}" cy="{cy + py:.1f}" r="{pr:.1f}" fill="{INK}"/>'
        f'<circle cx="{cx + px + 0.9:.1f}" cy="{cy + py - 1.1:.1f}" r="{max(0.9, pr*0.36):.1f}" fill="#FFFFFF"/>'
    )


# ---------------------------------------------------------------------------
# Signature-Harmonious 2-Color Resolution per Badge (NEVER clown-rainbow!)
# Returns (word_top_color, word_bot_color, logo_primary, logo_secondary)
# ---------------------------------------------------------------------------
def resolve_harmonious_palette(badge: dict):
    bid = badge["id"]
    grp = badge["group"]
    a1 = badge.get("accent", "#38BDF8")
    a2 = badge.get("accent2", a1)
    tier = badge.get("tier", "accent")

    # Authentic brand & flagship cinema harmonies (matching Signature's luxury restraint!)
    BRAND_OVERRIDES = {
        "sp-netflix":  ("#FF2E43", "#DC2626", "#FF2E43", "#FFE44D"),
        "sp-bilibili": ("#FB7299", "#F472B6", "#FB7299", "#38BDF8"),
        "sp-bstation": ("#38BDF8", "#FB7299", "#38BDF8", "#FB7299"),
        "sp-disney":   ("#E0F2FE", "#38BDF8", "#38BDF8", "#FDE047"),
        "sp-apple":    ("#FFFFFF", "#CBD5E1", "#F8FAFC", "#94A3B8"),
        "sp-prime":    ("#FFFFFF", "#7DD3FC", "#00A8E1", "#38BDF8"),
        "sp-youtube":  ("#FFFFFF", "#E2E8F0", "#FF1E38", "#FFFFFF"),
        "sp-hulu":     ("#4ADE80", "#1CE783", "#1CE783", "#A3FF12"),
        "sp-iqiyi":    ("#4ADE80", "#00CC4C", "#00CC4C", "#FFFFFF"),
        "sp-wetv":     ("#FFFFFF", "#E0F2FE", "#38BDF8", "#FB923C"),
        "sp-youku":    ("#FFFFFF", "#E2E8F0", "#38BDF8", "#F43F5E"),
        "sp-mgtv":     ("#FDE047", "#FB923C", "#FB923C", "#FACC15"),
        "sp-viutv":    ("#FFFFFF", "#E0F2FE", "#00AEEF", "#FBBF24"),
        "sp-tvb":      ("#FFFFFF", "#E2E8F0", "#3B82F6", "#22C55E"),
        "sp-max":      ("#C7D2FE", "#818CF8", "#6366F1", "#38BDF8"),
        "sp-crunchy":  ("#FDBA74", "#F97316", "#F97316", "#FFFFFF"),
        "sp-cctv":     ("#FFFFFF", "#FEE2E2", "#EF4444", "#F5C451"),
        "res-8k":      ("#FFF7D1", "#F5C451", "#F5C451", "#F97316"),
        "res-4k":      ("#FFF7D1", "#F5C451", "#F5C451", "#FBBF24"),
        "ed-imax":     ("#7DD3FC", "#38BDF8", "#38BDF8", "#FFFFFF"),
        "ed-imax-e":   ("#BAE6FD", "#38BDF8", "#38BDF8", "#F5C451"),
        "ed-criterion":("#FFF7D1", "#E2C07D", "#F5C451", "#FFFFFF"),
    }
    if bid in BRAND_OVERRIDES:
        return BRAND_OVERRIDES[bid]

    if grp == "gdv" or bid.startswith("vis-dv") or badge.get("icon") == "dolby":
        return ("#FFFFFF", "#E2E8F0", "#FFFFFF", a1)
    if badge.get("icon") == "dts":
        return ("#FFE4A0", "#FF8C00", "#FF8C00", "#FFE082")
    if badge.get("icon") == "prism" or bid.startswith("vis-hdr"):
        return ("#FFFFFF", "#F8FAFC", a1, a2)
    if grp in ("gs", "gdisc") and badge.get("icon") in ("disc", "remux"):
        return ("#E0F2FE", a1, a1, a2)
    if tier == "gold":
        return ("#FFF7D1", a1, a1, a2)
    if tier == "silver":
        return ("#F8FAFC", "#CBD5E1", a1, a2)
    if tier == "warn":
        return ("#FFE4E6", "#FB7185", "#F43F5E", "#FBBF24")
    # Default Signature-like restraint: crisp white-to-accent wordmark + accent logo!
    return ("#FFFFFF", a1, a1, a2)


# ---------------------------------------------------------------------------
# BESPOKE MONSTERIZED CLASSIC LOGOS!
# The actual iconic logos (Dolby Double-D, HDR Prism, DTS Rings, Blu-ray Disc,
# Bilibili Little TV, Netflix N, Disney+ Comet Arc, Prime Smile, YouTube Play Tooth,
# Youku >< Wink, ViuTV Eyeball, TVB RGB Bars, HBO/Max Eye, Apple Bite, etc.)
# transformed directly into cheeky crooked hand-inked monsters!
# ---------------------------------------------------------------------------
def monsterized_brand_logo_svg(badge: dict, c1: str, c2: str) -> str:
    bid = badge["id"]
    grp = badge["group"]
    icon = badge.get("icon", "star")
    S = f'stroke="{INK}" stroke-width="4.4" stroke-linejoin="miter" paint-order="stroke fill"'

    # 1. DOLBY DOUBLE-D MONSTER (The iconic opposing D-D themselves come alive!)
    if icon == "dolby" or bid.startswith("dv-") or (grp == "gv" and "dv" in bid):
        return f"""<svg width="86" height="68" viewBox="0 0 92 74" fill="none">
          <g {S}>
            <!-- Left crooked Dolby D -->
            <path d="M8 12 L27 10 L42 23 L40 53 L26 64 L7 61 Z" fill="#FFFFFF"/>
            <!-- Right crooked Dolby D -->
            <path d="M84 11 L65 10 L50 24 L52 53 L66 64 L85 60 Z" fill="#FFFFFF"/>
            <!-- Tiny mischievous Dolby-colored horns -->
            <polygon points="10,12 5,1 20,10" fill="{c2}"/>
            <polygon points="82,11 87,1 72,10" fill="{c2}"/>
          </g>
          {_eye(25, 31, 6.8, 1.5)}
          {_eye(67, 32, 6.2, -1.4)}
          <path d="M16 49 L25 46 L32 50" stroke="{INK}" stroke-width="3.4" fill="none"/>
          <path d="M60 50 L68 46 L76 49" stroke="{INK}" stroke-width="3.4" fill="none"/>
        </svg>"""

    # 2. HDR SPECTRAL PRISM RIBBON MONSTER (Classic 5-bar rainbow prism with cheeky eyes & grin!)
    if icon == "prism" or bid.startswith("vis-hdr"):
        return f"""<svg width="78" height="72" viewBox="0 0 84 78" fill="none">
          <g {S}>
            <polygon points="6,28 19,25 18,58 7,60" fill="#FF4D6D"/>
            <polygon points="21,17 34,15 33,65 21,66" fill="#FFB703"/>
            <polygon points="36,8 50,6 49,71 36,72" fill="#2EC4B6"/>
            <polygon points="52,16 65,18 64,65 52,64" fill="#3B82F6"/>
            <polygon points="67,27 79,29 78,58 67,57" fill="#A855F7"/>
          </g>
          {_eye(31, 34, 6.6, 1.3)}
          {_eye(52, 33, 5.8, -1.1)}
          <path d="M31 51 L41 55 L52 50" stroke="{INK}" stroke-width="3.8" fill="none"/>
          <polygon points="38,53 42,61 46,53" fill="#FFFFFF" stroke="{INK}" stroke-width="2.2"/>
        </svg>"""

    # 3. DTS ORANGE SOUNDWAVE RINGS MONSTER (Classic DTS concentric amber waves turning into roaring mouth!)
    if icon == "dts":
        return f"""<svg width="82" height="68" viewBox="0 0 88 74" fill="none">
          <g {S}>
            <!-- Roaring Amber DTS Wave Core -->
            <polygon points="10,20 26,11 45,17 48,37 42,58 22,64 8,50" fill="#FF8C00"/>
            <polygon points="21,37 44,31 44,51 24,54" fill="{INK}"/>
            <polygon points="26,37 30,44 34,36" fill="#FFFFFF" stroke="none"/>
            <polygon points="35,52 39,45 42,51" fill="#FFFFFF" stroke="none"/>
            <!-- Crooked DTS Concentric Acoustic Arcs -->
            <path d="M55 20 L65 26 L63 45 L55 53" stroke="#FFB703" stroke-width="6.5" fill="none" stroke-linecap="square"/>
            <path d="M67 11 L80 22 L78 51 L67 62" stroke="#FFE082" stroke-width="6.5" fill="none" stroke-linecap="square"/>
          </g>
          {_eye(24, 24, 6.4, 1.4)}
        </svg>"""

    # 4. BILIBILI LITTLE TV MONSTER (Classic Bilibili pink TV twisted into chaotic winking gremlin!)
    if bid in ("sp-bilibili", "sp-bstation"):
        return f"""<svg width="78" height="72" viewBox="0 0 84 78" fill="none">
          <g {S}>
            <!-- Classic Twitching Antennas -->
            <path d="M27 21 L14 4 M55 20 L69 3" stroke="{c1}" stroke-width="6.5" stroke-linecap="square"/>
            <!-- Crooked Pink Bili TV Shell -->
            <polygon points="9,22 74,18 77,64 11,68" fill="{c1}"/>
            <polygon points="17,29 66,26 69,56 19,59" fill="#131724" stroke-width="3.2"/>
          </g>
          <!-- Mischievous > < Comic Eyes + Cat Mouth :3 -->
          <path d="M25 36 L36 42 L26 48" stroke="#FFFFFF" stroke-width="4.5" stroke-linecap="square" fill="none"/>
          <path d="M59 35 L48 41 L58 47" stroke="#FFFFFF" stroke-width="4.5" stroke-linecap="square" fill="none"/>
          <path d="M36 51 L41 48 L46 52 L51 48" stroke="{c2}" stroke-width="3.2" fill="none"/>
        </svg>"""

    # 5. NETFLIX CRIMSON `N` MONSTER (Iconic N ribbon with devil horns & peeking eyes!)
    if bid == "sp-netflix":
        return f"""<svg width="64" height="72" viewBox="0 0 68 78" fill="none">
          <g {S}>
            <polygon points="13,16 6,2 25,13" fill="#FFE44D"/>
            <polygon points="53,15 62,1 43,12" fill="#FFE44D"/>
            <polygon points="10,70 12,15 27,14 43,45 42,13 58,15 56,69 42,70 26,39 25,70" fill="#E50914"/>
          </g>
          {_eye(20, 27, 5.8, 1.3)}
          {_eye(48, 27, 5.2, -1.2)}
        </svg>"""

    # 6. DISNEY+ COMET-STAR ARC MONSTER (Iconic Disney shooting arc + grinning star!)
    if bid == "sp-disney":
        return f"""<svg width="78" height="70" viewBox="0 0 84 74" fill="none">
          <path d="M8 56 C18 22 48 12 72 28" stroke="{INK}" stroke-width="11" stroke-linecap="round" fill="none"/>
          <path d="M8 56 C18 22 48 12 72 28" stroke="#38BDF8" stroke-width="5.5" stroke-linecap="round" fill="none"/>
          <g {S}>
            <polygon points="52,5 59,21 77,22 63,34 68,52 52,42 36,52 41,34 27,22 45,21" fill="#FDE047"/>
          </g>
          {_eye(47, 30, 5.2, 1.2)}
          {_eye(58, 29, 4.6, -1.0)}
        </svg>"""

    # 7. PRIME VIDEO SMILE-ARROW MONSTER (The iconic Prime smile arrow literally IS the monster's grin!)
    if bid == "sp-prime":
        return f"""<svg width="76" height="68" viewBox="0 0 82 72" fill="none">
          {_eye(26, 23, 9.0, 1.5)}
          {_eye(53, 21, 7.6, -1.2)}
          <path d="M12 41 C28 60 54 60 70 40" stroke="{INK}" stroke-width="11.5" stroke-linecap="round" fill="none"/>
          <path d="M12 41 C28 60 54 60 70 40" stroke="#00A8E1" stroke-width="6.5" stroke-linecap="round" fill="none"/>
          <polygon points="62,34 76,37 72,51" fill="#00A8E1" {S}/>
          <polygon points="32,51 36,59 41,52" fill="#FFFFFF" stroke="{INK}" stroke-width="2.2"/>
        </svg>"""

    # 8. YOUTUBE PLAY-TOOTH MONSTER (Classic red Play box turned into chomping mouth with Play triangle tooth!)
    if bid == "sp-youtube":
        return f"""<svg width="78" height="64" viewBox="0 0 84 68" fill="none">
          <g {S}>
            <polygon points="9,16 74,11 78,56 12,60" fill="#FF0033"/>
            <!-- Iconic Play Triangle turned into cheeky biting shark-tooth! -->
            <polygon points="34,23 58,35 33,47" fill="#FFFFFF"/>
          </g>
          {_eye(24, 21, 6.2, 1.4)}
          {_eye(60, 19, 5.4, -1.2)}
        </svg>"""

    # 9. VIUTV EYEBALL-DOT + BLUE TV MONSTER!
    if bid == "sp-viutv":
        return f"""<svg width="74" height="72" viewBox="0 0 78 76" fill="none">
          <g {S}>
            <!-- Iconic Amber i-Dot turned into Floating Monster Eyeball! -->
            <circle cx="24" cy="18" r="11.5" fill="#FBBF24"/>
            <circle cx="26" cy="18" r="4.8" fill="{INK}" stroke="none"/>
            <circle cx="28" cy="16" r="2" fill="#FFFFFF" stroke="none"/>
            <!-- Iconic ViuTV Blue TV Pill turned into Grinning Monster -->
            <polygon points="11,34 67,29 71,65 13,69" fill="#0099DC"/>
          </g>
          {_eye(32, 47, 6.0, 1.2)}
          {_eye(51, 46, 5.2, -1.0)}
          <path d="M32 59 L42 62 L53 57" stroke="{INK}" stroke-width="3.6" fill="none"/>
        </svg>"""

    # 10. YOUKU `><` WINKING MONSTER (Iconic blue & red `><` chevrons ARE winking monster eyes!)
    if bid == "sp-youku":
        return f"""<svg width="76" height="62" viewBox="0 0 82 66" fill="none">
          <path d="M12 14 L36 33 L12 52" stroke="{INK}" stroke-width="14" stroke-linecap="square" fill="none"/>
          <path d="M12 14 L36 33 L12 52" stroke="#38BDF8" stroke-width="8" stroke-linecap="square" fill="none"/>
          <path d="M70 14 L46 33 L70 52" stroke="{INK}" stroke-width="14" stroke-linecap="square" fill="none"/>
          <path d="M70 14 L46 33 L70 52" stroke="#F43F5E" stroke-width="8" stroke-linecap="square" fill="none"/>
          <path d="M30 52 L41 58 L52 52" stroke="#FFFFFF" stroke-width="4" fill="none"/>
        </svg>"""

    # 11. TVB RGB STRIPES MONSTER (3 iconic Blue/Green/Red stripes as quirky leaning mini-monsters!)
    if bid == "sp-tvb":
        return f"""<svg width="72" height="68" viewBox="0 0 76 72" fill="none">
          <g {S}>
            <polygon points="8,14 25,11 23,61 6,63" fill="#3B82F6"/>
            <polygon points="29,9 46,12 45,62 28,60" fill="#22C55E"/>
            <polygon points="50,13 68,10 66,61 49,63" fill="#EF4444"/>
          </g>
          {_eye(16, 28, 5.2, 1.0)}
          {_eye(37, 25, 5.6, 0.0)}
          {_eye(58, 28, 5.2, -1.0)}
        </svg>"""

    # 12. APPLE TV+ BITING SCREEN MONSTER!
    if bid in ("sp-apple", "sp-itunes"):
        return f"""<svg width="72" height="68" viewBox="0 0 78 72" fill="none">
          <g {S}>
            <polygon points="34,15 41,3 48,14" fill="{c2}"/>
            <polygon points="10,18 68,14 71,56 12,60" fill="#F8FAFC"/>
            <!-- Cheeky Bite-Mark Mouth on right edge! -->
            <polygon points="70,32 54,39 71,47" fill="{INK}" stroke="none"/>
            <polygon points="58,37 62,43 65,36" fill="#FFFFFF" stroke="none"/>
          </g>
          {_eye(31, 35, 6.8, 1.4)}
          {_eye(47, 34, 5.6, 1.0)}
        </svg>"""

    # 13. MAX / HBO EYEBALL-O MONSTER (Iconic bullseye O literally becomes a giant staring monster eye!)
    if bid == "sp-max":
        return f"""<svg width="68" height="68" viewBox="0 0 74 74" fill="none">
          <g {S}>
            <polygon points="36,5 62,15 69,39 58,64 33,69 10,56 6,30 19,10" fill="#6366F1"/>
          </g>
          {_eye(37, 37, 15.0, 2.5, -1.0)}
        </svg>"""

    # 13b. 腾讯视频 WeTV PLAY-PRISM MONSTER!
    if bid == "sp-wetv":
        return f"""<svg width="70" height="68" viewBox="0 0 76 72" fill="none">
          <g {S}>
            <polygon points="11,9 69,36 10,64" fill="#38BDF8"/>
            <polygon points="11,9 44,24 11,38" fill="#FB923C" stroke-width="2.6"/>
            <polygon points="10,64 44,48 11,36" fill="#22C55E" stroke-width="2.6"/>
          </g>
          {_eye(29, 31, 6.2, 1.4)}
          {_eye(43, 39, 5.2, -0.8)}
        </svg>"""

    # 13c. 爱奇艺 iQIYI GREEN EMERALD IMP!
    if bid == "sp-iqiyi":
        return f"""<svg width="70" height="64" viewBox="0 0 76 68" fill="none">
          <g {S}>
            <polygon points="9,15 66,11 70,54 11,58" fill="#00CC4C"/>
            <polygon points="18,14 14,3 28,12" fill="#A3FF12"/>
          </g>
          {_eye(28, 32, 7.0, 1.4)}
          {_eye(50, 31, 6.0, -1.0)}
          <path d="M30 46 L40 49 L50 45" stroke="{INK}" stroke-width="3.6" fill="none"/>
        </svg>"""

    # 13d. 芒果TV MANGO MONSTER!
    if bid == "sp-mgtv":
        return f"""<svg width="68" height="68" viewBox="0 0 74 74" fill="none">
          <g {S}>
            <polygon points="35,14 45,3 54,13 42,19" fill="#4ADE80"/>
            <polygon points="28,14 54,20 62,48 42,68 15,61 11,33" fill="#FB923C"/>
          </g>
          {_eye(30, 36, 6.6, 1.2)}
          {_eye(46, 35, 5.4, -1.0)}
          <path d="M29 51 L38 55 L48 50" stroke="{INK}" stroke-width="3.6" fill="none"/>
        </svg>"""

    # 13e. IMAX / IMAX ENHANCED WIDE-FRAME CINEMA MONSTER!
    if bid in ("ed-imax", "ed-imax-e"):
        return f"""<svg width="72" height="66" viewBox="0 0 78 70" fill="none">
          <g {S}>
            <polygon points="8,11 70,8 73,61 10,64" fill="#38BDF8"/>
            <polygon points="16,20 63,18 65,52 17,54" fill="#0D1322" stroke-width="3"/>
          </g>
          {_eye(32, 35, 7.2, 1.4)}
          {_eye(51, 34, 6.2, -1.2)}
          <path d="M31 46 L42 49 L52 45" stroke="#F5C451" stroke-width="3.6" fill="none"/>
        </svg>"""

    # 14. BLU-RAY / BDMV OPTICAL DISC MONSTER (Iconic Blu-ray Disc + Swoosh coming alive!)
    if icon == "disc" and grp in ("gs", "gdisc"):
        return f"""<svg width="72" height="70" viewBox="0 0 78 74" fill="none">
          <g {S}>
            <polygon points="38,5 63,14 71,38 59,62 34,68 11,55 7,29 20,10" fill="{c1}"/>
            <circle cx="38" cy="39" r="9.5" fill="{INK}"/>
          </g>
          {_eye(27, 24, 7.0, 1.4)}
          {_eye(49, 23, 5.8, -1.0)}
          <path d="M12 63 C30 72 52 70 69 57" stroke="{c2}" stroke-width="5" stroke-linecap="round" fill="none"/>
          <polygon points="44,53 48,61 52,51" fill="#FFFFFF" stroke="{INK}" stroke-width="2.2"/>
        </svg>"""

    # 15. REMUX FACETED MASTER DIAMOND MONSTER!
    if icon == "remux":
        return f"""<svg width="70" height="70" viewBox="0 0 74 74" fill="none">
          <g {S}>
            <polygon points="37,4 69,36 37,69 5,36" fill="{c1}"/>
            <polygon points="37,16 55,36 37,56 19,36" fill="{c2}" stroke-width="2.6"/>
          </g>
          {_eye(29, 34, 6.2, 1.2)}
          {_eye(45, 33, 5.4, -1.0)}
          <path d="M30 48 L37 51 L45 47" stroke="{INK}" stroke-width="3.4" fill="none"/>
        </svg>"""

    # 16. CODEC CHIP BUG-MONSTER (Silicon microchip with tiny wiggly legs & eyes in codec color!)
    if grp == "gvc":
        return f"""<svg width="68" height="68" viewBox="0 0 74 74" fill="none">
          <g {S}>
            <path d="M15 27 L4 21 M14 44 L3 48 M59 26 L70 20 M60 44 L71 49" stroke="{c1}" stroke-width="5.5"/>
            <path d="M27 15 L22 4 M47 15 L53 4" stroke="{c1}" stroke-width="5.5"/>
            <polygon points="16,17 57,15 61,55 15,58" fill="{c1}"/>
          </g>
          {_eye(28, 34, 6.6, 1.2)}
          {_eye(47, 33, 5.8, -1.0)}
          <path d="M26 48 L36 45 L46 48" stroke="{INK}" stroke-width="3.5" fill="none"/>
        </svg>"""

    # 17. SUBTITLES / FX / FORMATS / MOUNT: Crooked CC Comic Speech-Bubble Monster!
    if grp in ("gsub", "gsfmt", "gsubm"):
        spark = f'<polygon points="69,3 71,10 78,12 71,14 69,21 67,14 60,12 67,10" fill="{c2}" stroke="{INK}" stroke-width="2.4"/>' if bid == "sub-fx" else ""
        return f"""<svg width="72" height="68" viewBox="0 0 80 74" fill="none">
          <g {S}>
            <polygon points="10,16 68,12 72,52 38,55 22,69 25,55 8,53" fill="{c1}"/>
            {spark}
          </g>
          {_eye(29, 32, 6.6, 1.2)}
          {_eye(50, 31, 5.6, -1.0)}
          <path d="M33 45 L48 43" stroke="{INK}" stroke-width="3.8"/>
          <path d="M39 44 L41 53 L47 51 L45 43 Z" fill="#FF4D94" stroke="{INK}" stroke-width="2.4"/>
        </svg>"""

    # 18. RESOLUTION (4K / 8K / 1080p): NO bulky blob mascot — sleek tiny tilted golden crown/spark accent!
    if grp == "gr":
        return f"""<svg width="52" height="64" viewBox="0 0 56 70" fill="none">
          <g {S}>
            <polygon points="7,49 12,17 26,33 34,11 42,32 51,18 48,51" fill="{c1}"/>
          </g>
          {_eye(22, 40, 5.2, 1.0)}
          {_eye(36, 40, 4.6, -1.0)}
        </svg>"""

    # 19. OTHER STREAMING / TV: Crooked Minimal TV-Play Imp in authentic brand color!
    if grp == "gsp":
        return f"""<svg width="66" height="64" viewBox="0 0 72 68" fill="none">
          <g {S}>
            <path d="M24 19 L14 4 M48 18 L59 3" stroke="{c2}" stroke-width="5.2"/>
            <polygon points="8,21 63,17 66,57 10,61" fill="{c1}"/>
          </g>
          {_eye(27, 36, 6.2, 1.2)}
          {_eye(46, 35, 5.2, -1.0)}
          <path d="M28 49 L38 52 L48 48" stroke="{INK}" stroke-width="3.5" fill="none"/>
        </svg>"""

    # 20. CONTAINER / FPS / AUDIO / EDITION / RELEASE / FANSUB / REGION / LANG:
    # Clean, lightweight crooked signature doodle (ZERO bulky cartoon clutter!)
    if grp == "gfps":
        return f"""<svg width="52" height="58" viewBox="0 0 56 62" fill="none">
          <path d="M6 18 L24 14 L14 33 L32 28 L16 55 L48 25 L30 27 L44 7 Z" fill="{c1}" {S}/>
        </svg>"""

    if grp in ("grg", "gfan", "greg", "gla", "gqual", "gctn", "gbd", "gcs", "ged", "ga", "gc"):
        # Crisp crooked jagged signature accent spark/fang-slash in the badge's own accent color!
        return f"""<svg width="42" height="56" viewBox="0 0 46 62" fill="none">
          <polygon points="23,4 30,22 44,24 31,34 36,56 22,42 9,53 14,34 3,24 17,22" fill="{c1}" {S}/>
          {_eye(23, 30, 5.2, 0.8)}
        </svg>"""

    return ""


def _render_crooked_word_svg(text: str, seed_key: str, c1: str, c2: str, scale: float = 1.05, uid: str = "m") -> str:
    """
    Renders ASCII text using our authentic Image-2 (`font41`–`font82`) wild jagged strokes!
    Uses multi-variant per-letter selection + alternating tilt + bounce + cohesive 2-tone gradient!
    """
    up = text.upper()
    x_cursor = 14.0
    back_shadow = []
    ink_outline = []
    color_strokes = []
    gloss_strokes = []

    for i, ch in enumerate(up):
        variants = CROOKED_VARIANTS.get(ch, CROOKED_VARIANTS[" "])
        v_idx = _seed_hash(seed_key, i * 7 + 3) % len(variants)
        adv, paths = variants[v_idx]
        if not paths:
            x_cursor += 24.0
            continue

        s1 = _seed_f(seed_key, i * 3 + 1)
        s2 = _seed_f(seed_key, i * 3 + 2)
        s3 = _seed_f(seed_key, i * 3 + 3)
        sign = -1.0 if i % 2 == 0 else 1.0
        angle = sign * (5.5 + abs(s1) * 7.0)  # Wild Image-2 +/- 5.5°..12.5° crookedness!
        dy = s2 * 5.2
        sc = 0.93 + (s3 + 1.0) * 0.07

        tf = f"translate({x_cursor:.1f}, {7.0 + dy:.1f}) rotate({angle:.1f} {adv*0.5:.1f} 30) scale({sc:.2f})"
        tf_sh = f"translate({x_cursor + 4.0:.1f}, {12.0 + dy:.1f}) rotate({angle:.1f} {adv*0.5:.1f} 30) scale({sc:.2f})"

        for p in paths:
            back_shadow.append(f'<path d="{p}" transform="{tf_sh}"/>')
            ink_outline.append(f'<path d="{p}" transform="{tf}"/>')
            color_strokes.append(f'<path d="{p}" transform="{tf}"/>')
            gloss_strokes.append(f'<path d="{p}" transform="translate(-1.2,-1.2) {tf}"/>')

        x_cursor += adv * 0.93 + 3.0

    total_w = int(round(x_cursor + 18))
    total_h = 80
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
      <g stroke="#030408" stroke-width="16" stroke-linecap="square" stroke-linejoin="miter" opacity="0.88">{"".join(back_shadow)}</g>
      <g stroke="{INK}" stroke-width="14.5" stroke-linecap="square" stroke-linejoin="miter">{"".join(ink_outline)}</g>
      <g stroke="url(#{gid})" stroke-width="7.4" stroke-linecap="square" stroke-linejoin="miter">{"".join(color_strokes)}</g>
      <g stroke="#FFFFFF" stroke-width="1.9" stroke-linecap="square" stroke-linejoin="miter" opacity="0.58">{"".join(gloss_strokes)}</g>
    </svg>"""


def _render_crooked_cjk_html(text: str, seed_key: str, c1: str, c2: str, fs: int = 62) -> str:
    """Renders CJK with cohesive Signature-grade 2-tone palette + wild crooked tilts + jagged comic ink!"""
    spans = []
    for i, ch in enumerate(text):
        s1 = _seed_f(seed_key, i * 5 + 1)
        s2 = _seed_f(seed_key, i * 5 + 2)
        sign = -1.0 if i % 2 == 0 else 1.0
        angle = sign * (5.5 + abs(s1) * 7.0)
        dy = s2 * 5.2
        col = c1 if i % 2 == 0 else c2
        spans.append(
            f'<span class="mc-cjk-ch" style="font-size:{fs}px;color:{col};'
            f'transform:translateY({dy:.1f}px) rotate({angle:.1f}deg);">{html_lib.escape(ch)}</span>'
        )
    return f'<span class="mc-cjk-wrap">{"".join(spans)}</span>'


def _render_mixed_crooked(text: str, seed_key: str, c1: str, c2: str, scale: float, uid: str) -> str:
    """Cleanly splits mixed CJK + ASCII so ASCII always uses authentic Image-2 crooked strokes!"""
    parts = []
    buf = ""
    buf_cjk = None
    for ch in text:
        is_c = "\u4e00" <= ch <= "\u9fff"
        if buf_cjk is None:
            buf = ch
            buf_cjk = is_c
        elif is_c == buf_cjk or (not buf_cjk and ch == " "):
            buf += ch
        else:
            parts.append((buf_cjk, buf.strip()))
            buf = ch
            buf_cjk = is_c
    if buf.strip():
        parts.append((buf_cjk, buf.strip()))

    html_parts = []
    for idx, (is_c, seg) in enumerate(parts):
        if not seg:
            continue
        if is_c:
            fs = 62 if len(seg) <= 4 else 54
            html_parts.append(_render_crooked_cjk_html(seg, f"{seed_key}_{idx}", c1, c2, fs=fs))
        else:
            html_parts.append(_render_crooked_word_svg(seg, f"{seed_key}_{idx}", c1, c2, scale=scale, uid=f"{uid}_{idx}"))
    return "".join(html_parts)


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
  -webkit-text-stroke: 11px #07090F;
  paint-order: stroke fill;
}
"""

SHARED_SVG = """
<svg width="0" height="0" style="position:absolute;width:0;height:0;overflow:hidden">
  <defs>
    <filter id="comic_jagged" x="-10%" y="-10%" width="120%" height="120%">
      <feTurbulence type="fractalNoise" baseFrequency="0.065" numOctaves="2" seed="7" result="noise"/>
      <feDisplacementMap in="SourceGraphic" in2="noise" scale="3.0" xChannelSelector="R" yChannelSelector="G"/>
    </filter>
  </defs>
</svg>
"""


def render_monster_html(badge: dict) -> str:
    bid = badge["id"]
    grp = badge["group"]
    lbl = badge["label"]
    sub = badge.get("sub", "")

    w1, w2, l1, l2 = resolve_harmonious_palette(badge)
    logo_svg = monsterized_brand_logo_svg(badge, l1, l2)

    n = len(lbl)
    scale = 1.28 if n <= 3 else (1.12 if n <= 6 else (0.98 if n <= 9 else 0.86))
    uid = bid.replace("-", "_")

    word_html = _render_mixed_crooked(lbl, bid, w1, w2, scale=scale, uid=uid)

    sub_html = ""
    if sub and len(sub) <= 5 and not has_cjk(sub) and grp in ("gr", "gsfmt", "gsub", "gsubm", "greg", "gqual"):
        w_tag = max(62, len(sub) * 20 + 24)
        sub_html = f"""<svg width="{w_tag}" height="50" viewBox="0 0 {w_tag} 50" fill="none" style="margin-left:2px;">
          <polygon points="8,11 {w_tag-4},5 {w_tag-9},42 4,45" fill="#04050A" transform="translate(3,4)"/>
          <polygon points="8,11 {w_tag-4},5 {w_tag-9},42 4,45" fill="{l1}" stroke="{INK}" stroke-width="4.4" stroke-linejoin="miter" paint-order="stroke fill"/>
          <text x="{w_tag/2:.1f}" y="33" text-anchor="middle" font-family="'Arial Black','Bahnschrift',sans-serif" font-weight="900" font-size="22" fill="{INK}" transform="rotate(-5 {w_tag/2:.1f} 26)">{html_lib.escape(sub)}</text>
        </svg>"""

    return f"""<div class="m-wrap" id="badge">
      <div class="m-inner">
        {logo_svg}{word_html}{sub_html}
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
    print(f"Done monster-comic v3: {len(targets)} full-bleed 128px Logo-Monster PNG badges!")


if __name__ == "__main__":
    render_monster_pack()
