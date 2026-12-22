"""
CineBadges — Theme #7: Monster Comic v2 (全字符独立配色 · 0-9 / A-Z 专属歪扭手绘怪兽字库!)
Every single digit (0-9) and letter (A-Z) is its OWN individually art-directed, crooked,
jagged comic monster character with its OWN distinct neo-pop color and built-in anatomy
(horns, googly eyes, shark fangs, sticking tongues, bat ears, lightning bolts, tails)!
Zero repetitive left-side group mascots — every word spells out a completely unique
multi-colored monster parade!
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
CANVAS_H = 210
TARGET_H = 128

INK = "#090B14"

# ---------------------------------------------------------------------------
# Curated Per-Character Vibrant Monster Palette (36 distinct lively assignments
# designed so common cinema words like 4K, HDR10+, ATMOS, DTS:X, HEVC, AV1,
# DOLBY, VISION, BLU-RAY, WEB-DL, NETFLIX, VIUTV, FRDS, MKV, ASS, PGS, SRT
# ALWAYS produce rich, joyful, zero-monotone color combinations!)
# Format: (fill_top, fill_bot, accent_prop)
# ---------------------------------------------------------------------------
CHAR_COLORS = {
    # Digits 0-9
    "0": ("#C084FC", "#9333EA", "#FFE44D"),  # Electric Violet + Gold horn
    "1": ("#4ADE80", "#10B981", "#FF4D94"),  # Neon Mint + Pink mohawk
    "2": ("#38BDF8", "#0284C7", "#FFE44D"),  # Pop Sky Blue + Gold teeth
    "3": ("#FB7185", "#E11D48", "#38F2FF"),  # Bubblegum Rose + Aqua tongue
    "4": ("#FF9F1C", "#EA580C", "#FFE44D"),  # Electric Tangerine + Lightning Gold
    "5": ("#FACC15", "#EAB308", "#FF4D94"),  # Acid Banana + Pink cap
    "6": ("#2DD4BF", "#0D9488", "#FF7A1A"),  # Cyber Teal + Orange antenna
    "7": ("#FF5CA8", "#DB2777", "#A3FF12"),  # Hot Magenta + Slime fins
    "8": ("#818CF8", "#4F46E5", "#FFE44D"),  # Indigo Pop + Gold feelers
    "9": ("#A3FF12", "#22C55E", "#FF4D94"),  # Toxic Slime + Pink tail
    # Letters A-Z
    "A": ("#FF5E7E", "#E11D48", "#FFE44D"),  # Punchy Coral-Red + Gold horns
    "B": ("#38BDF8", "#2563EB", "#FFE44D"),  # Electric Cobalt + Gold fin
    "C": ("#A3FF12", "#16A34A", "#FF4D94"),  # Slime Chomper + Pink accent
    "D": ("#00E5FF", "#0284C7", "#FFE44D"),  # Laser Cyan + Gold horn
    "E": ("#60A5FA", "#3B82F6", "#A3FF12"),  # Bright Azure + Lime claws
    "F": ("#2DD4BF", "#0D9488", "#FF4D94"),  # Aqua Imp + Pink tongue
    "G": ("#4ADE80", "#15803D", "#FF9F1C"),  # Emerald Gator + Orange eye
    "H": ("#FF4D94", "#BE185D", "#FFE44D"),  # Bubblegum Pink + Gold horns
    "I": ("#FFE44D", "#F59E0B", "#00E5FF"),  # Electric Yellow + Cyan tuft
    "J": ("#C084FC", "#7E22CE", "#A3FF12"),  # Grape Slime + Lime drip
    "K": ("#A3FF12", "#10B981", "#FF4D94"),  # Electric Lime + Pink spark
    "L": ("#FDE047", "#EAB308", "#FF5E7E"),  # Canary Yellow + Coral boots
    "M": ("#F59E0B", "#D97706", "#38F2FF"),  # Amber Bat + Cyan eyes
    "N": ("#FF2E4C", "#B91C1C", "#FFE44D"),  # Crimson Devil-N + Gold horns
    "O": ("#E879F9", "#A21CAF", "#FFE44D"),  # Orchid Ring + Gold rim
    "P": ("#FB923C", "#EA580C", "#38F2FF"),  # Tangerine Cyclops + Cyan crown
    "Q": ("#34D399", "#059669", "#FF4D94"),  # Mint Devil-Tail + Pink tip
    "R": ("#FFE066", "#F59E0B", "#FF4D94"),  # Solar Gold Dino + Pink spikes
    "S": ("#22D3EE", "#0891B2", "#FF4D94"),  # Cyber Snake + Pink forked tongue
    "T": ("#38F2FF", "#0284C7", "#FFE44D"),  # Hammerhead Aqua + Gold grin
    "U": ("#A78BFA", "#6D28D9", "#A3FF12"),  # Lavender Bucket + Slime horns
    "V": ("#FF8C1A", "#DC2626", "#FFE44D"),  # Flame Alien + Gold antennae
    "W": ("#F472B6", "#DB2777", "#FFE44D"),  # Flamingo Mega-W + Gold crown
    "X": ("#A3FF12", "#65A30D", "#FF4D94"),  # Acid Ninja-X + Pink mask
    "Y": ("#38BDF8", "#6366F1", "#FFE44D"),  # Sky Stalk-Y + Gold eyes
    "Z": ("#FFE44D", "#EA580C", "#38F2FF"),  # Zap-Bolt Z + Cyan spark
    # Punctuation mini-critters
    "+": ("#FF4D94", "#F59E0B", "#FFE44D"),
    "-": ("#FFE44D", "#FB923C", "#FFFFFF"),
    ":": ("#38F2FF", "#A855F7", "#FFE44D"),
    ".": ("#A3FF12", "#22C55E", "#FFFFFF"),
    "/": ("#FB7185", "#F43F5E", "#FFE44D"),
    "&": ("#C084FC", "#EC4899", "#FFE44D"),
    "'": ("#FFE44D", "#F97316", "#FFFFFF"),
}

CJK_PALETTE = [
    ("#FFE44D", "#F59E0B", "#00E5FF"),
    ("#FF5CA8", "#E11D48", "#FFE44D"),
    ("#38F2FF", "#2563EB", "#A3FF12"),
    ("#A3FF12", "#16A34A", "#FF4D94"),
    ("#C084FC", "#7C3AED", "#FFE44D"),
    ("#FF9F1C", "#EA580C", "#38F2FF"),
    ("#2DD4BF", "#0D9488", "#FF5CA8"),
    ("#FB7185", "#F43F5E", "#FFE44D"),
]


def _eye(cx, cy, r=6.2, px_off=1.2, py_off=0.0):
    """Crisp cartoon googly eye (white sclera, thick ink ring, dark pupil, bright glint)."""
    pr = max(2.2, r * 0.44)
    return (
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFFFFF" stroke="{INK}" stroke-width="3"/>'
        f'<circle cx="{cx + px_off:.1f}" cy="{cy + py_off:.1f}" r="{pr:.1f}" fill="{INK}"/>'
        f'<circle cx="{cx + px_off + 1.0:.1f}" cy="{cy + py_off - 1.2:.1f}" r="{max(1.0, pr*0.38):.1f}" fill="#FFFFFF"/>'
    )


def _glint(d):
    """Crisp glossy vinyl comic edge highlight."""
    return f'<path d="{d}" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" fill="none" opacity="0.62"/>'


# ---------------------------------------------------------------------------
# ALL 36 BESPOKE CROOKED ANGULAR MONSTER GLYPHS (0-9, A-Z) + SYMBOLS
# Canvas box per glyph: x in [0..adv], y in [0..84] (main body roughly y=14..74,
# top horns/antennae extend into y=2..16, tails/feet extend to y=74..82!)
# Returns (advance_width, body_svg_with_fill_placeholder, extras_svg_over_body)
# Using {FILL} and {ACC} placeholders so each character gets its unique gradient!
# ---------------------------------------------------------------------------
def build_monster_glyph(ch: str, fill_ref: str, acc: str):
    c = ch.upper()
    F = fill_ref
    A = acc
    S = f'stroke="{INK}" stroke-width="4.4" stroke-linejoin="miter" paint-order="stroke fill"'
    SH = f'stroke="{INK}" stroke-width="5.2" stroke-linejoin="miter" paint-order="stroke fill"'
    # Hole color matches dark card void cleanly while keeping dark ink rim!
    HOLE = "#10131D"

    # ============================== DIGITS 0-9 ==============================
    if c == "0":
        # Cyclops Donut Monster — crooked angular ring + giant cyclops eyeball inside + top horn!
        body = f'''
          <polygon points="22,15 31,1 40,15" fill="{A}" {SH}/>
          <polygon points="16,14 45,12 56,34 51,67 30,75 9,64 6,31" fill="{F}" {S}/>
          <polygon points="21,28 40,27 42,57 22,59" fill="{HOLE}" stroke="{INK}" stroke-width="3.6"/>
        '''
        extras = (
            _eye(31, 43, 8.2, 1.5, -0.5)
            + f'<path d="M21 63 L31 67 L42 62" stroke="{INK}" stroke-width="3.4" fill="none"/>'
            + _glint("M14 28 L19 19 L35 18")
        )
        return 62, body, extras

    if c == "1":
        # Spiky Mohawk Stick Monster — crooked tall pillar + jagged mohawk + googly eyes + cheeky fang!
        body = f'''
          <polygon points="17,16 14,1 26,11 35,0 41,15" fill="{A}" {SH}/>
          <polygon points="9,26 26,12 41,14 38,63 49,62 48,74 9,75 10,63 21,63 23,31 11,36" fill="{F}" {S}/>
        '''
        extras = (
            _eye(26, 26, 5.5, 1.2)
            + _eye(36, 25, 4.5, -0.8)
            + f'<path d="M23 42 L35 40" stroke="{INK}" stroke-width="3.2"/>'
            + f'<polygon points="28,42 31,49 34,41" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>'
            + _glint("M28 19 L27 56")
        )
        return 54, body, extras

    if c == "2":
        # Swan-Neck Chomp Monster — crooked angular 2 + googly eyes on crest + chomping teeth on base!
        body = f'''
          <polygon points="8,28 19,12 45,13 54,28 46,44 26,60 54,58 55,74 7,74 8,60 35,38 38,26 24,25 18,34" fill="{F}" {S}/>
        '''
        extras = (
            _eye(27, 21, 5.4, 1.2)
            + _eye(40, 21, 4.4, -0.8)
            + f'<polygon points="26,60 30,68 34,60" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>'
            + f'<polygon points="39,59 43,67 47,59" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>'
            + _glint("M19 18 L39 18")
        )
        return 60, body, extras

    if c == "3":
        # Twin-Belly Grin Monster — crooked angular 3 + mismatched eyes + cheeky cyan tongue peeking out!
        body = f'''
          <polygon points="10,14 47,12 55,27 41,42 56,55 46,74 9,73 10,59 37,60 39,51 22,47 22,36 37,34 38,25 11,26" fill="{F}" {S}/>
        '''
        extras = (
            _eye(34, 21, 5.5, 1.2)
            + _eye(45, 22, 4.2, -0.6)
            + f'<path d="M16 49 L27 48 L26 60 L15 58 Z" fill="{A}" {SH}/>'
            + _glint("M16 18 L41 17")
        )
        return 61, body, extras

    if c == "4":
        # Lightning-Horned Triangle Monster — plump bright lightning horn on peak + staring eye inside 4 + side fang!
        body = f'''
          <polygon points="32,14 43,0 41,10 53,5 44,18" fill="{A}" {SH}/>
          <polygon points="33,12 48,14 46,47 56,46 55,59 46,59 45,74 30,75 31,59 5,60 6,46" fill="{F}" {S}/>
          <polygon points="21,47 33,28 32,47" fill="{HOLE}" stroke="{INK}" stroke-width="3.2"/>
        '''
        extras = (
            _eye(39, 34, 6.2, -1.2)
            + f'<polygon points="17,59 21,67 25,59" fill="#FFFFFF" stroke="{INK}" stroke-width="2.2"/>'
            + _glint("M14 48 L33 21")
        )
        return 61, body, extras

    if c == "5":
        # Grumpy Cap Monster — crooked angular 5 + fierce cute eyes under roof + spiky chin teeth!
        body = f'''
          <polygon points="40,13 52,1 55,16" fill="{A}" {SH}/>
          <polygon points="12,13 51,11 50,24 25,25 23,36 47,36 55,52 46,74 9,73 11,59 38,60 40,49 10,48" fill="{F}" {S}/>
        '''
        extras = (
            _eye(23, 39, 5.6, 1.2)
            + _eye(36, 40, 4.6, -0.8)
            + f'<polygon points="22,60 26,68 30,60" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>'
            + _glint("M17 18 L43 17")
        )
        return 60, body, extras

    if c == "6":
        # Chubby Belly Cyclops — curly top antenna + crooked 6 + giant goofy eyeball in lower belly!
        body = f'''
          <path d="M40 13 L48 3 L54 9" stroke="{A}" stroke-width="5" fill="none" stroke-linecap="square"/>
          <polygon points="44,12 18,14 7,39 10,67 31,75 53,66 54,43 34,37 22,42 26,26 45,24" fill="{F}" {S}/>
          <polygon points="22,50 40,49 41,62 23,63" fill="{HOLE}" stroke="{INK}" stroke-width="3.2"/>
        '''
        extras = (
            _eye(32, 55, 7.6, 1.4)
            + _glint("M15 36 L22 20 L39 18")
        )
        return 60, body, extras

    if c == "7":
        # Shark-Jaw Boomerang Monster — crooked 7 + slanted shark eyes + sharp teeth under top bar!
        body = f'''
          <polygon points="7,14 55,11 54,25 32,75 16,74 36,27 8,28" fill="{F}" {S}/>
        '''
        extras = (
            _eye(25, 20, 5.2, 1.2)
            + _eye(39, 19, 4.4, -0.8)
            + f'<polygon points="15,28 19,36 23,28" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>'
            + f'<polygon points="24,27 28,35 32,27" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>'
            + _glint("M13 19 L46 17")
        )
        return 60, body, extras

    if c == "8":
        # Twin-Stack Bug Monster — antennae + crooked 8 + twin eyes in top loop + zig-zag grin in bottom!
        body = f'''
          <path d="M21 13 L14 3 M41 13 L49 3" stroke="{A}" stroke-width="4.8" fill="none"/>
          <polygon points="17,13 44,12 52,29 44,42 55,56 46,74 16,75 7,57 17,43 9,29" fill="{F}" {S}/>
          <polygon points="22,23 39,23 38,35 23,35" fill="{HOLE}" stroke="{INK}" stroke-width="3"/>
          <polygon points="21,50 41,49 40,63 22,63" fill="{HOLE}" stroke="{INK}" stroke-width="3"/>
        '''
        extras = (
            _eye(24, 28, 5.8, 1.2)
            + _eye(39, 27, 4.8, -0.8)
            + f'<path d="M20 56 L27 52 L34 59 L42 54" stroke="{A}" stroke-width="3.6" fill="none"/>'
            + _glint("M15 24 L21 17")
        )
        return 60, body, extras

    if c == "9":
        # Big-Head Tadpole Monster — giant staring eye in top head + spiky tail curl at bottom!
        body = f'''
          <polygon points="16,13 45,12 55,33 48,66 20,75 11,64 36,61 40,46 17,48 7,33" fill="{F}" {S}/>
          <polygon points="20,23 39,23 39,37 21,37" fill="{HOLE}" stroke="{INK}" stroke-width="3.2"/>
          <polygon points="13,65 5,74 19,73" fill="{A}" {S}/>
        '''
        extras = (
            _eye(30, 30, 7.6, 1.4)
            + _glint("M15 22 L23 17 L40 17")
        )
        return 60, body, extras

    # ============================== LETTERS A-Z ==============================
    if c == "A":
        # Pointy-Eared Pyramid Monster — bright plump devil horns at peak + wide peeking eyes + fang triangle!
        body = f'''
          <polygon points="19,18 11,1 30,13" fill="{A}" {SH}/>
          <polygon points="43,17 52,0 33,13" fill="{A}" {SH}/>
          <polygon points="31,11 58,73 41,75 37,61 23,62 19,75 4,73" fill="{F}" {S}/>
          <polygon points="31,32 37,49 24,49" fill="{HOLE}" stroke="{INK}" stroke-width="3"/>
        '''
        extras = (
            _eye(25, 31, 5.5, 1.2)
            + _eye(38, 30, 4.6, -0.8)
            + f'<polygon points="26,61 30,69 34,61" fill="#FFFFFF" stroke="{INK}" stroke-width="2.2"/>'
            + _glint("M14 58 L28 21")
        )
        return 62, body, extras

    if c == "B":
        # Chubby Twin-Tooth Monster — spiky back fin + crooked B + eyes in upper bump + fang grin in lower!
        body = f'''
          <polygon points="9,24 2,17 10,33 2,42 10,50" fill="{A}" {S}/>
          <polygon points="10,13 43,12 52,26 42,41 55,55 46,74 9,74" fill="{F}" {S}/>
          <polygon points="24,23 37,24 36,35 24,35" fill="{HOLE}" stroke="{INK}" stroke-width="3"/>
          <polygon points="24,49 40,49 39,62 24,62" fill="{HOLE}" stroke="{INK}" stroke-width="3"/>
        '''
        extras = (
            _eye(26, 26, 5.6, 1.2)
            + _eye(38, 25, 4.6, -0.8)
            + f'<polygon points="28,49 32,57 36,49" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>'
            + _glint("M16 20 L16 62")
        )
        return 60, body, extras

    if c == "C":
        # Pac-Chomper Jaw Monster — wide open crooked C-jaw lined with sharp shark fangs + peeking eyes!
        body = f'''
          <polygon points="53,23 39,11 14,15 5,42 15,72 42,75 54,60 41,53 33,60 22,57 20,30 33,25 41,32" fill="{F}" {S}/>
        '''
        extras = (
            _eye(25, 22, 5.8, 1.4)
            + _eye(37, 20, 4.5, -0.6)
            + f'<polygon points="35,28 38,37 43,31" fill="#FFFFFF" stroke="{INK}" stroke-width="2.1"/>'
            + f'<polygon points="34,58 39,49 43,56" fill="#FFFFFF" stroke="{INK}" stroke-width="2.1"/>'
            + _glint("M13 38 L18 22")
        )
        return 59, body, extras

    if c == "D":
        # Round-Bellied Horned Monster — crooked D + plump top devil horn + cheerful cyclops eye in belly!
        body = f'''
          <polygon points="13,15 8,0 28,13" fill="{A}" {SH}/>
          <polygon points="9,13 39,12 56,33 52,63 36,74 8,74" fill="{F}" {S}/>
          <polygon points="24,27 39,29 41,56 24,59" fill="{HOLE}" stroke="{INK}" stroke-width="3.2"/>
        '''
        extras = (
            _eye(33, 41, 7.6, 1.4)
            + f'<path d="M23 63 L33 67 L43 62" stroke="{INK}" stroke-width="3.2" fill="none"/>'
            + _glint("M16 21 L16 62")
        )
        return 61, body, extras

    if c == "E":
        # Three-Claw Comb Monster — crooked E + eyes on spine + sharp claw-tips on the 3 bars!
        body = f'''
          <polygon points="9,13 52,11 50,25 25,26 25,36 46,35 45,48 25,49 25,60 52,59 51,74 8,74" fill="{F}" {S}/>
          <polygon points="50,14 58,18 49,23" fill="{A}" stroke="{INK}" stroke-width="2.6"/>
          <polygon points="45,38 53,41 44,46" fill="{A}" stroke="{INK}" stroke-width="2.6"/>
          <polygon points="50,62 58,66 49,71" fill="{A}" stroke="{INK}" stroke-width="2.6"/>
        '''
        extras = (
            _eye(19, 28, 5.4, 1.2)
            + _eye(19, 43, 4.5, 1.0)
            + _glint("M16 19 L43 17")
        )
        return 60, body, extras

    if c == "F":
        # Flag-Tongue Imp — crooked F + googly eyes + cheeky pink wiggly tongue off middle bar!
        body = f'''
          <polygon points="9,13 52,11 50,26 25,27 25,37 45,36 44,50 25,51 24,74 8,74" fill="{F}" {S}/>
          <path d="M43 40 L55 42 L53 53 L43 49 Z" fill="{A}" stroke="{INK}" stroke-width="3.2"/>
        '''
        extras = (
            _eye(22, 22, 5.6, 1.2)
            + _eye(35, 21, 4.6, -0.8)
            + _glint("M16 20 L16 63")
        )
        return 58, body, extras

    if c == "G":
        # Biting Gator Monster — crooked G + peeking eye on top arch + biting fang on inward bar!
        body = f'''
          <polygon points="53,23 39,11 14,15 5,43 15,72 47,74 55,44 33,43 32,55 40,56 38,61 21,60 20,30 35,24 43,31" fill="{F}" {S}/>
        '''
        extras = (
            _eye(24, 22, 5.8, 1.4)
            + _eye(37, 21, 4.5, -0.6)
            + f'<polygon points="36,43 40,51 44,43" fill="#FFFFFF" stroke="{INK}" stroke-width="2.1"/>'
            + _glint("M13 39 L18 22")
        )
        return 60, body, extras

    if c == "H":
        # Twin-Tower Bridge Monster — plump bright horns on both pillars + mismatched pillar eyes + stitched bridge grin!
        body = f'''
          <polygon points="11,14 9,0 25,13" fill="{A}" {SH}/>
          <polygon points="51,14 55,0 38,13" fill="{A}" {SH}/>
          <polygon points="8,13 24,12 24,35 40,34 40,12 56,14 55,74 39,75 40,49 24,50 23,74 7,73" fill="{F}" {S}/>
        '''
        extras = (
            _eye(16, 26, 5.8, 1.2)
            + _eye(48, 25, 4.8, -1.0)
            + f'<path d="M22 43 L28 40 L33 45 L41 41" stroke="{INK}" stroke-width="3.2" fill="none"/>'
            + _glint("M15 36 L15 64")
        )
        return 62, body, extras

    if c == "I":
        # Totem Cyclops Pillar — bright spiky hair tuft + wobbly crooked I + giant center cyclops eye!
        body = f'''
          <polygon points="13,14 10,1 21,9 29,0 33,14" fill="{A}" {SH}/>
          <polygon points="7,13 37,11 36,24 29,25 29,61 37,61 36,74 6,75 7,62 15,61 15,25 7,25" fill="{F}" {S}/>
        '''
        extras = (
            _eye(22, 42, 7.2, 1.0)
            + _glint("M12 18 L30 17")
        )
        return 43, body, extras

    if c == "J":
        # Hook-Tail Slime Monster — crooked J + googly eyes + slime drip blob at bottom hook!
        body = f'''
          <polygon points="26,13 48,11 46,60 33,75 12,73 6,56 19,51 23,60 32,58 33,25 24,25" fill="{F}" {S}/>
          <polygon points="16,72 13,82 23,74" fill="{A}" stroke="{INK}" stroke-width="2.6"/>
        '''
        extras = (
            _eye(34, 24, 5.6, -1.0)
            + _eye(43, 25, 4.4, -0.8)
            + _glint("M38 32 L38 56")
        )
        return 53, body, extras

    if c == "K":
        # Kick-Boxing Spiky Monster — crooked K + angry-cute eyes + comic star kick!
        body = f'''
          <polygon points="8,13 24,12 24,35 42,12 56,16 37,41 58,72 41,75 24,49 23,74 7,74" fill="{F}" {S}/>
          <polygon points="52,4 54,10 60,12 54,14 52,20 50,14 44,12 50,10" fill="{A}" stroke="{INK}" stroke-width="2.2"/>
        '''
        extras = (
            _eye(17, 26, 5.6, 1.4)
            + _eye(17, 41, 4.5, 1.2)
            + _glint("M15 50 L15 65")
        )
        return 62, body, extras

    if c == "L":
        # Boot-Foot Monster — long wobbly neck + top eyes + chunky claw toes at bottom-right!
        body = f'''
          <polygon points="9,12 26,13 25,58 53,56 54,74 8,74" fill="{F}" {S}/>
          <polygon points="52,58 60,61 52,65" fill="{A}" stroke="{INK}" stroke-width="2.6"/>
          <polygon points="52,66 60,70 51,73" fill="{A}" stroke="{INK}" stroke-width="2.6"/>
        '''
        extras = (
            _eye(17, 24, 5.8, 1.4)
            + _eye(18, 38, 4.6, 1.2)
            + f'<path d="M24 65 L39 64" stroke="{INK}" stroke-width="3.2"/>'
            + _glint("M15 44 L15 65")
        )
        return 60, body, extras

    if c == "M":
        # Twin-Horned Bat Monster — crooked wide M + eyes on both peaks + vampire fangs on middle V!
        body = f'''
          <polygon points="6,74 10,12 24,13 35,38 46,12 60,14 64,74 49,75 48,37 35,58 22,38 20,74" fill="{F}" {S}/>
        '''
        extras = (
            _eye(18, 25, 5.4, 1.2)
            + _eye(52, 24, 5.0, -1.0)
            + f'<polygon points="30,49 33,59 36,51" fill="#FFFFFF" stroke="{INK}" stroke-width="2.1"/>'
            + f'<polygon points="36,50 40,59 42,48" fill="#FFFFFF" stroke="{INK}" stroke-width="2.1"/>'
            + _glint("M14 45 L14 66")
        )
        return 68, body, extras

    if c == "N":
        # Devil-Horned Zigzag Monster — plump bright devil horns on both peaks + sneaky eyes + crooked bold N!
        body = f'''
          <polygon points="11,15 5,0 25,13" fill="{A}" {SH}/>
          <polygon points="51,15 58,0 38,13" fill="{A}" {SH}/>
          <polygon points="8,74 10,12 25,13 42,46 42,12 56,14 55,74 41,75 23,41 22,74" fill="{F}" {S}/>
        '''
        extras = (
            _eye(18, 26, 5.6, 1.4)
            + _eye(48, 26, 4.8, -1.0)
            + _glint("M15 44 L15 65")
        )
        return 62, body, extras

    if c == "O":
        # Big-Mouth Ring Monster — chunky crooked polygon O + two eyes on top rim + fang inside mouth!
        body = f'''
          <polygon points="29,11 51,18 58,43 49,68 27,75 9,64 6,36 14,17" fill="{F}" {S}/>
          <polygon points="22,33 41,32 42,56 23,58" fill="{HOLE}" stroke="{INK}" stroke-width="3.4"/>
        '''
        extras = (
            _eye(24, 21, 5.8, 1.2)
            + _eye(39, 20, 4.8, -0.8)
            + f'<polygon points="26,33 30,42 34,33" fill="#FFFFFF" stroke="{INK}" stroke-width="2.2"/>'
            + f'<polygon points="34,56 38,48 41,56" fill="#FFFFFF" stroke="{INK}" stroke-width="2.2"/>'
            + _glint("M13 38 L17 24")
        )
        return 63, body, extras

    if c == "P":
        # Lollipop-Head Cyclops — tiny crooked crown + crooked P + giant eye in upper loop!
        body = f'''
          <polygon points="21,12 24,2 32,9 39,2 42,13" fill="{A}" {S}/>
          <polygon points="9,74 10,13 44,12 54,28 45,49 25,49 24,74" fill="{F}" {S}/>
          <polygon points="24,24 39,25 38,37 24,38" fill="{HOLE}" stroke="{INK}" stroke-width="3"/>
        '''
        extras = (
            _eye(33, 30, 7.2, 1.2)
            + _glint("M16 22 L16 64")
        )
        return 59, body, extras

    if c == "Q":
        # Devil-Tail Ring Monster — crooked O body + sharp arrow-tipped devil tail bottom-right!
        body = f'''
          <polygon points="28,11 50,18 57,43 47,68 26,74 9,63 6,35 14,17" fill="{F}" {S}/>
          <polygon points="22,31 40,31 40,54 22,55" fill="{HOLE}" stroke="{INK}" stroke-width="3.4"/>
          <path d="M39 54 L54 70" stroke="{INK}" stroke-width="9" stroke-linecap="square"/>
          <path d="M39 54 L54 70" stroke="{A}" stroke-width="4.5" stroke-linecap="square"/>
          <polygon points="50,74 62,76 58,64" fill="{A}" stroke="{INK}" stroke-width="3"/>
        '''
        extras = (
            _eye(24, 22, 5.6, 1.2)
            + _eye(39, 21, 4.6, -0.8)
            + _glint("M14 38 L17 24")
        )
        return 65, body, extras

    if c == "R":
        # Strutting Dino-Leg Monster — spiky dorsal fins + eye inside loop + kicking monster leg!
        body = f'''
          <polygon points="10,22 2,16 10,32 2,40 10,48" fill="{A}" {S}/>
          <polygon points="9,74 10,13 44,12 54,28 42,46 57,72 41,75 28,49 24,49 24,74" fill="{F}" {S}/>
          <polygon points="24,24 38,24 38,36 24,36" fill="{HOLE}" stroke="{INK}" stroke-width="3"/>
        '''
        extras = (
            _eye(32, 29, 6.8, 1.4)
            + _glint("M16 22 L16 64")
        )
        return 61, body, extras

    if c == "S":
        # Slithering Fang-Snake Monster — crooked lightning S + eyes on top hood + forked pink tongue!
        body = f'''
          <polygon points="49,17 26,11 8,24 14,43 39,50 37,59 12,58 9,71 37,75 55,61 49,40 24,33 25,24 47,26" fill="{F}" {S}/>
          <path d="M47 21 L57 17 M53 19 L59 23" stroke="{A}" stroke-width="3.6" fill="none" stroke-linecap="round"/>
        '''
        extras = (
            _eye(22, 21, 5.4, 1.4)
            + _eye(34, 19, 4.4, -0.6)
            + _glint("M16 32 L40 42")
        )
        return 60, body, extras

    if c == "T":
        # Hammerhead Shark Monster — wide crooked T-bar with eyes on LEFT & RIGHT hammer tips + grin!
        body = f'''
          <polygon points="5,14 58,11 56,28 39,28 38,74 22,75 24,28 6,29" fill="{F}" {S}/>
        '''
        extras = (
            _eye(14, 20, 5.5, 1.2)
            + _eye(49, 19, 5.2, -1.2)
            + f'<path d="M24 36 L31 40 L38 35" stroke="{INK}" stroke-width="3.4" fill="none"/>'
            + f'<polygon points="28,38 31,45 34,37" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>'
            + _glint("M28 45 L28 66")
        )
        return 62, body, extras

    if c == "U":
        # Smiling Bucket Monster — plump bright twin horns on U tips + googly eyes + goofy stitched smile on bottom!
        body = f'''
          <polygon points="11,15 5,0 24,13" fill="{A}" {SH}/>
          <polygon points="50,15 58,0 39,13" fill="{A}" {SH}/>
          <polygon points="8,13 24,13 24,55 39,55 40,12 56,14 53,67 32,75 10,67" fill="{F}" {S}/>
        '''
        extras = (
            _eye(17, 29, 5.6, 1.2)
            + _eye(47, 28, 4.8, -1.0)
            + f'<path d="M20 64 L31 68 L44 63" stroke="{INK}" stroke-width="3.4" fill="none"/>'
            + _glint("M14 40 L15 60")
        )
        return 62, body, extras

    if c == "V":
        # Pointy-Chin Alien Monster — twin alien antennae + crooked sharp V + eyes + tiny chin fang!
        body = f'''
          <path d="M16 13 L10 3 M48 13 L55 3" stroke="{A}" stroke-width="4.8" fill="none"/>
          <circle cx="10" cy="3" r="3.5" fill="{A}" stroke="{INK}" stroke-width="2.2"/>
          <circle cx="55" cy="3" r="3.5" fill="{A}" stroke="{INK}" stroke-width="2.2"/>
          <polygon points="6,14 23,13 33,51 43,12 59,15 39,74 25,74" fill="{F}" {S}/>
        '''
        extras = (
            _eye(18, 25, 5.5, 1.4)
            + _eye(47, 24, 4.8, -1.2)
            + _glint("M16 36 L28 65")
        )
        return 63, body, extras

    if c == "W":
        # Crown-Spiked Mega Monster — wide jagged W + eyes + grinning jagged bottom!
        body = f'''
          <polygon points="5,14 20,13 25,49 34,25 43,25 51,49 56,12 71,15 58,74 44,74 37,49 30,74 16,74" fill="{F}" {S}/>
          <polygon points="32,24 38,11 44,24" fill="{A}" {S}/>
        '''
        extras = (
            _eye(22, 57, 5.4, 1.2)
            + _eye(52, 57, 4.8, -1.0)
            + _glint("M12 22 L19 52")
        )
        return 74, body, extras

    if c == "X":
        # Crossbones Ninja Monster — wild crooked X + mismatched eyes right at intersection!
        body = f'''
          <polygon points="8,14 24,11 33,31 44,12 59,16 42,43 59,72 42,75 32,53 21,74 6,71 23,43" fill="{F}" {S}/>
        '''
        extras = (
            _eye(27, 42, 5.6, 1.0)
            + _eye(39, 41, 4.6, -1.0)
            + f'<path d="M27 52 L38 51" stroke="{A}" stroke-width="3.6"/>'
            + _glint("M15 20 L27 36")
        )
        return 63, body, extras

    if c == "Y":
        # Slingshot Stalk-Eye Monster — crooked Y with big googly eyeballs perched on BOTH top branches!
        body = f'''
          <polygon points="7,14 23,12 32,34 42,12 57,15 39,48 38,74 23,75 24,48" fill="{F}" {S}/>
        '''
        extras = (
            _eye(16, 16, 6.4, 1.2)
            + _eye(48, 16, 5.6, -1.2)
            + f'<path d="M26 53 L32 57 L37 52" stroke="{INK}" stroke-width="3.2" fill="none"/>'
            + _glint("M29 58 L29 69")
        )
        return 62, body, extras

    if c == "Z":
        # Zap-Bolt Lightning Monster — crooked jagged Z + eyes + zapping tail spark!
        body = f'''
          <polygon points="8,14 55,11 54,25 27,59 55,58 54,74 6,74 8,60 35,26 9,27" fill="{F}" {S}/>
          <polygon points="55,5 58,11 64,12 58,15 56,21 53,15 47,13 53,11" fill="{A}" stroke="{INK}" stroke-width="2"/>
        '''
        extras = (
            _eye(22, 20, 5.2, 1.2)
            + _eye(35, 19, 4.4, -0.8)
            + _glint("M16 66 L46 65")
        )
        return 61, body, extras

    # ============================== PUNCTUATION ==============================
    if c == "+":
        body = f'<polygon points="18,16 32,15 32,33 48,32 49,47 32,47 32,64 17,64 18,47 3,48 3,33 18,33" fill="{F}" {S}/>'
        extras = _eye(25, 40, 5.8, 1.0)
        return 52, body, extras

    if c == "-":
        body = f'<polygon points="4,37 32,34 31,49 3,51" fill="{F}" {S}/>'
        return 36, body, ""

    if c == ":":
        body = ""
        extras = _eye(14, 28, 7.0, 1.2) + _eye(15, 56, 6.4, -1.0)
        return 30, body, extras

    if c == ".":
        body = ""
        extras = _eye(14, 62, 6.8, 1.0)
        return 28, body, extras

    if c == "/":
        body = f'<polygon points="24,11 36,13 15,75 3,73" fill="{F}" {S}/>'
        return 39, body, ""

    if c == "&":
        # Clear recognizable Ampersand Monster with open right cross-tail!
        body = f'''
          <polygon points="24,12 43,17 41,33 29,42 44,53 51,42 58,48 48,62 56,72 44,75 37,67 23,75 8,62 11,44 21,37 15,23" fill="{F}" {S}/>
          <polygon points="23,21 32,22 31,30 23,31" fill="{HOLE}" stroke="{INK}" stroke-width="2.6"/>
          <polygon points="20,49 32,51 29,61 19,59" fill="{HOLE}" stroke="{INK}" stroke-width="2.6"/>
        '''
        extras = _eye(28, 25, 5.2, 1.0) + _eye(25, 54, 5.4, 1.2)
        return 60, body, extras

    if c == "'":
        body = f'<polygon points="7,11 19,12 13,31 5,29" fill="{F}" {S}/>'
        return 22, body, ""

    return 24, "", ""


def has_cjk(text: str) -> bool:
    return any("\u4e00" <= ch <= "\u9fff" for ch in text)


def _seed_val(key: str, idx: int) -> float:
    h = hashlib.md5(f"{key}:{idx}".encode("utf-8")).digest()
    return (h[0] / 255.0) * 2.0 - 1.0


def _render_ascii_monster_word(text: str, seed_key: str, scale: float = 1.0, uid: str = "m") -> str:
    """Renders any ASCII string as a multi-colored crooked monster-character parade!"""
    up = text.upper()
    x_cursor = 10.0
    defs = []
    shadow_layers = []
    char_layers = []

    for i, ch in enumerate(up):
        if ch == " ":
            x_cursor += 24.0
            continue
        c1, c2, acc = CHAR_COLORS.get(ch, ("#FFE44D", "#FF8C1A", "#00E5FF"))
        gid = f"mg_{uid}_{i}"
        defs.append(
            f'<linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0%" stop-color="{c1}"/><stop offset="100%" stop-color="{c2}"/>'
            f'</linearGradient>'
        )
        adv, body, extras = build_monster_glyph(ch, f"url(#{gid})", acc)
        if not body and not extras:
            x_cursor += adv
            continue

        # Playful alternating "东扭西歪" tilt + energetic bounce!
        s1 = _seed_val(seed_key, i * 4 + 1)
        s2 = _seed_val(seed_key, i * 4 + 2)
        s3 = _seed_val(seed_key, i * 4 + 3)
        sign = -1.0 if i % 2 == 0 else 1.0
        angle = sign * (4.5 + abs(s1) * 6.0)  # +/- 4.5°..10.5°
        dy = s2 * 5.2
        sc = 0.94 + (s3 + 1.0) * 0.06

        cx = adv * 0.5
        tf = f"translate({x_cursor:.1f}, {8.0 + dy:.1f}) rotate({angle:.1f} {cx:.1f} 42) scale({sc:.2f})"
        tf_sh = f"translate({x_cursor + 4.2:.1f}, {13.0 + dy:.1f}) rotate({angle:.1f} {cx:.1f} 42) scale({sc:.2f})"

        if body:
            shadow_layers.append(f'<g transform="{tf_sh}" opacity="0.88" style="filter:brightness(0);">{body}</g>')
        char_layers.append(f'<g transform="{tf}">{body}{extras}</g>')
        x_cursor += adv - 2.0

    total_w = int(round(x_cursor + 16))
    total_h = 98
    sw_w = int(round(total_w * scale))
    sw_h = int(round(total_h * scale))
    return f"""<svg width="{sw_w}" height="{sw_h}" viewBox="0 0 {total_w} {total_h}" fill="none" xmlns="http://www.w3.org/2000/svg">
      <defs>{"".join(defs)}</defs>
      {"".join(shadow_layers)}
      {"".join(char_layers)}
    </svg>"""


def _cjk_char_monster_prop(idx: int, acc: str) -> str:
    """Attaches a playful rotating mini-monster trait (horns, peeking eye, fang, lightning) directly onto each Hanzi!"""
    kind = idx % 4
    if kind == 0:
        # Twin little devil horns perched on top of the character!
        return f"""<svg class="mc-prop" style="top:-14px;left:50%;transform:translateX(-50%);" width="46" height="22" viewBox="0 0 46 22" fill="none">
          <polygon points="6,19 2,2 19,16" fill="{acc}" stroke="{INK}" stroke-width="4.4" stroke-linejoin="miter" paint-order="stroke fill"/>
          <polygon points="40,19 44,2 27,16" fill="{acc}" stroke="{INK}" stroke-width="4.4" stroke-linejoin="miter" paint-order="stroke fill"/>
        </svg>"""
    if kind == 1:
        # Giant googly monster eyeball perched cheekily at top-right!
        return f"""<svg class="mc-prop" style="top:-10px;right:-6px;" width="26" height="26" viewBox="0 0 26 26" fill="none">
          <circle cx="13" cy="13" r="10" fill="#FFFFFF" stroke="{INK}" stroke-width="3.4"/>
          <circle cx="15" cy="13" r="4.4" fill="{INK}"/>
          <circle cx="16.5" cy="11.5" r="1.7" fill="#FFFFFF"/>
        </svg>"""
    if kind == 2:
        # Spiky shark fangs peeking from the bottom edge!
        return f"""<svg class="mc-prop" style="bottom:-9px;left:50%;transform:translateX(-50%);" width="32" height="16" viewBox="0 0 32 16" fill="none">
          <polygon points="4,2 10,14 15,2" fill="#FFFFFF" stroke="{INK}" stroke-width="2.8"/>
          <polygon points="17,2 23,14 28,2" fill="#FFFFFF" stroke="{INK}" stroke-width="2.8"/>
        </svg>"""
    # Comic lightning sparkle + cute peeking eyes on top-left!
    return f"""<svg class="mc-prop" style="top:-12px;left:-4px;" width="28" height="24" viewBox="0 0 28 24" fill="none">
      <polygon points="14,2 17,9 25,11 17,14 14,22 11,14 3,11 11,9" fill="{acc}" stroke="{INK}" stroke-width="2.6"/>
    </svg>"""


def _render_cjk_monster_word(text: str, seed_key: str, fs: int = 68) -> str:
    """Every single Chinese character gets its OWN bright color, crooked angle, bounce, & monster trait!"""
    base_off = abs(int(_seed_val(seed_key, 99) * 100))
    spans = []
    for i, ch in enumerate(text):
        c1, c2, acc = CJK_PALETTE[(base_off + i) % len(CJK_PALETTE)]
        s1 = _seed_val(seed_key, i * 5 + 1)
        s2 = _seed_val(seed_key, i * 5 + 2)
        sign = -1.0 if i % 2 == 0 else 1.0
        angle = sign * (5.0 + abs(s1) * 6.5)
        dy = s2 * 5.5
        prop = _cjk_char_monster_prop(base_off + i, acc)
        spans.append(
            f'<span class="mc-cjk-box" style="transform:translateY({dy:.1f}px) rotate({angle:.1f}deg);">'
            f'{prop}'
            f'<span class="mc-cjk-ch" style="font-size:{fs}px;color:{c1};">{html_lib.escape(ch)}</span>'
            f'</span>'
        )
    return f'<span class="mc-cjk-wrap">{"".join(spans)}</span>'


def _render_mixed_monster(text: str, seed_key: str, scale: float, uid: str) -> str:
    """Cleanly splits mixed CJK + ASCII (e.g. '芒果TV', 'AI修复', 'RAW 无字', 'FIX字幕侠') so ASCII uses our 36 monster glyphs!"""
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
            fs = 66 if len(seg) <= 4 else 56
            html_parts.append(_render_cjk_monster_word(seg, f"{seed_key}_{idx}", fs=fs))
        else:
            html_parts.append(_render_ascii_monster_word(seg, f"{seed_key}_{idx}", scale=scale, uid=f"{uid}_{idx}"))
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
  height: 210px;
  padding: 24px 28px;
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
  gap: 4px;
  filter: drop-shadow(4px 5px 0px rgba(4,5,10,0.92));
}
.mc-cjk-box {
  position: relative;
  display: inline-flex;
  align-items: center;
  justify-content: center;
}
.mc-cjk-ch {
  display: inline-block;
  font-family: 'Noto Sans SC', 'Microsoft YaHei', sans-serif;
  font-weight: 900;
  line-height: 1.05;
  -webkit-text-stroke: 12px #090B14;
  paint-order: stroke fill;
  filter: url(#comic_jagged);
}
.mc-prop {
  position: absolute;
  pointer-events: none;
  z-index: 3;
}
"""

SHARED_SVG = """
<svg width="0" height="0" style="position:absolute;width:0;height:0;overflow:hidden">
  <defs>
    <filter id="comic_jagged" x="-10%" y="-10%" width="120%" height="120%">
      <feTurbulence type="fractalNoise" baseFrequency="0.065" numOctaves="2" seed="11" result="noise"/>
      <feDisplacementMap in="SourceGraphic" in2="noise" scale="2.6" xChannelSelector="R" yChannelSelector="G"/>
    </filter>
  </defs>
</svg>
"""


def render_monster_html(badge: dict) -> str:
    bid = badge["id"]
    grp = badge["group"]
    lbl = badge["label"]
    sub = badge.get("sub", "")

    n = len(lbl)
    scale = 1.24 if n <= 3 else (1.08 if n <= 6 else (0.94 if n <= 10 else 0.82))
    uid = bid.replace("-", "_")

    word_html = _render_mixed_monster(lbl, bid, scale=scale, uid=uid)

    sub_html = ""
    if sub and len(sub) <= 5 and not has_cjk(sub) and grp in ("gr", "gsfmt", "gsub", "gsubm", "greg", "gqual"):
        # Crooked hand-cut colorful comic tag with matching mini-monster energy!
        c1, _, acc = CJK_PALETTE[abs(int(_seed_val(bid, 77) * 50)) % len(CJK_PALETTE)]
        w_tag = max(66, len(sub) * 21 + 26)
        sub_html = f"""<svg width="{w_tag}" height="56" viewBox="0 0 {w_tag} 56" fill="none" style="margin-left:3px;">
          <polygon points="8,14 {w_tag-4},7 {w_tag-9},46 4,49" fill="#04050A" transform="translate(3,4)"/>
          <polygon points="8,14 {w_tag-4},7 {w_tag-9},46 4,49" fill="{c1}" stroke="{INK}" stroke-width="4.5" stroke-linejoin="miter"/>
          <polygon points="{w_tag-12},8 {w_tag-4},1 {w_tag-5},13" fill="{acc}" stroke="{INK}" stroke-width="2.6"/>
          <text x="{w_tag/2:.1f}" y="37" text-anchor="middle" font-family="'Arial Black','Bahnschrift',sans-serif" font-weight="900" font-size="22" fill="{INK}" transform="rotate(-5 {w_tag/2:.1f} 30)">{html_lib.escape(sub)}</text>
        </svg>"""

    return f"""<div class="m-wrap" id="badge">
      <div class="m-inner">
        {word_html}{sub_html}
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
    print(f"Done monster-comic v2: {len(targets)} full-bleed 128px multi-color monster-glyph PNG badges!")


if __name__ == "__main__":
    render_monster_pack()
