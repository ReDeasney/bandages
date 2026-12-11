"""
CineBadges Renderer — Generates 3 distinct luxury visual styles:
  1. cinema-glass  (影院暗黑微光胶囊 — Obsidian glass pill + specular rim + micro glyph)
  2. floating-logo (纯品牌悬浮字标 — Unified cinema wordmarks & emblems, zero outer frame)
  3. studio-pro    (高端极简双色块 — Split-chamber mastering-monitor precision tags)

Renders both:
  - 4x Retina transparent RGBA PNGs (exact 128px height, crisp anti-aliased Chromium + Pillow)
  - Standalone crisp SVG assets (matching viewBox & vector icons)
"""

import os
import json
import math
import html as html_lib
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

from catalog import GROUPS, BADGES

ROOT = Path(__file__).resolve().parent
STYLES = ["cinema-glass", "floating-logo", "studio-pro"]
CANVAS_H = 128


# ---------------------------------------------------------------------------
# Color helpers
# ---------------------------------------------------------------------------
def hex_to_rgb(h: str):
    h = h.lstrip("#")
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))


def luminance(h: str) -> float:
    r, g, b = [c / 255.0 for c in hex_to_rgb(h)]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ink(bg_hex: str) -> str:
    return "#090C12" if luminance(bg_hex) > 0.48 else "#FFFFFF"


def has_cjk(text: str) -> bool:
    return any("\u4e00" <= ch <= "\u9fff" for ch in text)


# ---------------------------------------------------------------------------
# Bespoke 24x24 Geometric Vector Icons (clean, sharp, cinema-authentic)
# ---------------------------------------------------------------------------
def get_icon_svg(icon_key: str, color: str, color2: str = None, size: int = 36, uid: str = "g") -> str:
    c2 = color2 or color
    grad_id = f"ic_{uid}"
    defs = f"""<defs>
      <linearGradient id="{grad_id}" gradientUnits="userSpaceOnUse" x1="2" y1="2" x2="22" y2="22">
        <stop offset="0%" stop-color="{color}"/>
        <stop offset="100%" stop-color="{c2}"/>
      </linearGradient>
    </defs>"""
    fill = f"url(#{grad_id})" if color != c2 else color

    if icon_key == "dolby":
        # Authentic opposing Double-D cinema emblem
        body = f"""
        <rect x="2" y="4" width="9.2" height="16" rx="0" fill="none"/>
        <path d="M2.5 4.5H6.2C9.4 4.5 11.4 7.4 11.4 12C11.4 16.6 9.4 19.5 6.2 19.5H2.5V4.5Z" fill="{fill}"/>
        <path d="M21.5 4.5H17.8C14.6 4.5 12.6 7.4 12.6 12C12.6 16.6 14.6 19.5 17.8 19.5H21.5V4.5Z" fill="{fill}"/>
        """
    elif icon_key == "dts":
        # Sleek precision acoustic arc / concentric sound wave
        body = f"""
        <circle cx="7.5" cy="12" r="3.2" fill="{fill}"/>
        <path d="M12.6 7.8C14.6 9.8 14.6 14.2 12.6 16.2" stroke="{fill}" stroke-width="2.4" stroke-linecap="round" fill="none"/>
        <path d="M16.2 4.8C19.8 8.4 19.8 15.6 16.2 19.2" stroke="{fill}" stroke-width="2.4" stroke-linecap="round" fill="none"/>
        """
    elif icon_key == "prism":
        # 5-bar spectral HDR light prism
        body = f"""
        <rect x="2.2" y="8" width="2.8" height="8" rx="1.4" fill="#38BDF8"/>
        <rect x="6.4" y="5" width="2.8" height="14" rx="1.4" fill="#34D399"/>
        <rect x="10.6" y="3" width="2.8" height="18" rx="1.4" fill="#FBBF24"/>
        <rect x="14.8" y="5" width="2.8" height="14" rx="1.4" fill="#FB923C"/>
        <rect x="19.0" y="8" width="2.8" height="8" rx="1.4" fill="#F43F5E"/>
        """
    elif icon_key == "remux":
        # Faceted master diamond + disc center
        body = f"""
        <polygon points="12,2.5 21.5,12 12,21.5 2.5,12" stroke="{fill}" stroke-width="2.2" fill="none" stroke-linejoin="round"/>
        <polygon points="12,6.8 17.2,12 12,17.2 6.8,12" fill="{fill}"/>
        """
    elif icon_key == "disc":
        # Precision optical Blu-ray disc with laser glint
        body = f"""
        <circle cx="12" cy="12" r="9" stroke="{fill}" stroke-width="2.2" fill="none"/>
        <circle cx="12" cy="12" r="3" stroke="{fill}" stroke-width="2" fill="none"/>
        <path d="M15.8 6.4L13.8 9.2" stroke="{fill}" stroke-width="2.2" stroke-linecap="round"/>
        <path d="M8.2 17.6L10.2 14.8" stroke="{fill}" stroke-width="2.2" stroke-linecap="round"/>
        """
    elif icon_key == "web":
        # Clean streaming meridian globe
        body = f"""
        <circle cx="12" cy="12" r="8.8" stroke="{fill}" stroke-width="2.1" fill="none"/>
        <ellipse cx="12" cy="12" rx="4.2" ry="8.8" stroke="{fill}" stroke-width="1.8" fill="none"/>
        <line x1="3.4" y1="12" x2="20.6" y2="12" stroke="{fill}" stroke-width="1.8"/>
        """
    elif icon_key == "tv":
        body = f"""
        <rect x="2.5" y="5" width="19" height="12.5" rx="2.5" stroke="{fill}" stroke-width="2.1" fill="none"/>
        <line x1="8" y1="20.5" x2="16" y2="20.5" stroke="{fill}" stroke-width="2.2" stroke-linecap="round"/>
        """
    elif icon_key == "warn":
        body = f"""
        <path d="M12 3.5L21 19.5H3L12 3.5Z" stroke="{fill}" stroke-width="2.1" stroke-linejoin="round" fill="none"/>
        <line x1="12" y1="9.5" x2="12" y2="14" stroke="{fill}" stroke-width="2.2" stroke-linecap="round"/>
        <circle cx="12" cy="16.8" r="1.2" fill="{fill}"/>
        """
    elif icon_key == "res":
        # Cinema screen frame with corner ticks
        body = f"""
        <rect x="2.5" y="4.5" width="19" height="15" rx="3" stroke="{fill}" stroke-width="2.1" fill="none"/>
        <path d="M6.5 9.5V8H8.5M17.5 14.5V16H15.5" stroke="{fill}" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
        <circle cx="12" cy="12" r="2.2" fill="{fill}"/>
        """
    elif icon_key == "cube3d":
        body = f"""
        <path d="M12 3L20 7.5V16.5L12 21L4 16.5V7.5L12 3Z" stroke="{fill}" stroke-width="2" stroke-linejoin="round" fill="none"/>
        <path d="M12 12L20 7.5M12 12L4 7.5M12 12V21" stroke="{fill}" stroke-width="1.8" stroke-linecap="round"/>
        """
    elif icon_key == "chip":
        # Silicon encoder chip
        body = f"""
        <rect x="6" y="6" width="12" height="12" rx="2.5" stroke="{fill}" stroke-width="2.1" fill="none"/>
        <rect x="9.5" y="9.5" width="5" height="5" rx="1" fill="{fill}"/>
        <path d="M9 2.5V5.5M15 2.5V5.5M9 18.5V21.5M15 18.5V21.5M2.5 9H5.5M2.5 15H5.5M18.5 9H21.5M18.5 15H21.5" stroke="{fill}" stroke-width="2" stroke-linecap="round"/>
        """
    elif icon_key == "bit":
        # Stepped bit-depth gradient bars
        body = f"""
        <rect x="3" y="13" width="3.6" height="7" rx="1.2" fill="{fill}" opacity="0.45"/>
        <rect x="8.2" y="9.5" width="3.6" height="10.5" rx="1.2" fill="{fill}" opacity="0.72"/>
        <rect x="13.4" y="6" width="3.6" height="14" rx="1.2" fill="{fill}" opacity="0.9"/>
        <rect x="18.6" y="3.5" width="2.8" height="16.5" rx="1.2" fill="{fill}"/>
        """
    elif icon_key == "wave":
        # Hi-Res audio waveform
        body = f"""
        <rect x="2.8" y="9.5" width="2.4" height="5" rx="1.2" fill="{fill}"/>
        <rect x="6.8" y="6" width="2.4" height="12" rx="1.2" fill="{fill}"/>
        <rect x="10.8" y="3" width="2.4" height="18" rx="1.2" fill="{fill}"/>
        <rect x="14.8" y="6" width="2.4" height="12" rx="1.2" fill="{fill}"/>
        <rect x="18.8" y="9.5" width="2.4" height="5" rx="1.2" fill="{fill}"/>
        """
    elif icon_key == "speaker":
        # Precision surround speaker + acoustic arcs
        body = f"""
        <path d="M3.5 9.2H7.2L12 5.2V18.8L7.2 14.8H3.5V9.2Z" fill="{fill}"/>
        <path d="M15.2 8.8C16.8 10.4 16.8 13.6 15.2 15.2" stroke="{fill}" stroke-width="2.2" stroke-linecap="round" fill="none"/>
        <path d="M18.2 6C21.2 9 21.2 15 18.2 18" stroke="{fill}" stroke-width="2.2" stroke-linecap="round" fill="none"/>
        """
    elif icon_key == "fps":
        # Cinema motion frame / shutter
        body = f"""
        <circle cx="12" cy="12" r="8.8" stroke="{fill}" stroke-width="2.1" fill="none"/>
        <polygon points="10,8.2 16.5,12 10,15.8" fill="{fill}"/>
        """
    elif icon_key == "imax":
        # Expanded tall cinema aspect frame
        body = f"""
        <rect x="2.5" y="4" width="19" height="16" rx="2.5" stroke="{fill}" stroke-width="2.2" fill="none"/>
        <line x1="2.5" y1="8.2" x2="21.5" y2="8.2" stroke="{fill}" stroke-width="1.5" opacity="0.6"/>
        <line x1="2.5" y1="15.8" x2="21.5" y2="15.8" stroke="{fill}" stroke-width="1.5" opacity="0.6"/>
        """
    elif icon_key == "star":
        # Prestige 4-point cinema sparkle
        body = f"""
        <path d="M12 2.5L14.4 9.6L21.5 12L14.4 14.4L12 21.5L9.6 14.4L2.5 12L9.6 9.6L12 2.5Z" fill="{fill}"/>
        """
    elif icon_key == "sp_nf":
        # Crisp N ribbon mark
        body = f"""
        <path d="M5.5 20V4H9.2L14.8 14.2V4H18.5V20H14.8L9.2 9.8V20H5.5Z" fill="{fill}"/>
        """
    elif icon_key == "sp_apple":
        # Minimalist Apple TV screen-play mark
        body = f"""
        <rect x="2.8" y="4.5" width="18.4" height="13" rx="3.2" stroke="{fill}" stroke-width="2.2" fill="none"/>
        <polygon points="10.2,8.4 15.6,11 10.2,13.6" fill="{fill}"/>
        <line x1="8.5" y1="20.2" x2="15.5" y2="20.2" stroke="{fill}" stroke-width="2.2" stroke-linecap="round"/>
        """
    elif icon_key == "sp_disney":
        # Shooting arc + star
        body = f"""
        <path d="M3 16.5C6.5 8.5 15.5 6.5 21 11.5" stroke="{fill}" stroke-width="2.3" stroke-linecap="round" fill="none"/>
        <path d="M18.5 5.5L19.6 8.4L22.5 9.5L19.6 10.6L18.5 13.5L17.4 10.6L14.5 9.5L17.4 8.4L18.5 5.5Z" fill="{fill}"/>
        """
    elif icon_key == "sp_max":
        body = f"""
        <circle cx="12" cy="12" r="8.5" stroke="{fill}" stroke-width="2.5" fill="none"/>
        <circle cx="12" cy="12" r="3.6" fill="{fill}"/>
        """
    elif icon_key == "sp_prime":
        # Prime smile arrow
        body = f"""
        <path d="M4 13.5C8.5 17.8 15.5 17.8 19.5 13.2" stroke="{fill}" stroke-width="2.4" stroke-linecap="round" fill="none"/>
        <path d="M16.5 12.2L20.2 12.5L19.2 16.2" stroke="{fill}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
        <circle cx="12" cy="8.5" r="2.6" fill="{fill}"/>
        """
    elif icon_key == "sp_bili":
        # Cute minimal TV antennas + screen
        body = f"""
        <path d="M8 3.5L10.5 6.5M16 3.5L13.5 6.5" stroke="{fill}" stroke-width="2.1" stroke-linecap="round"/>
        <rect x="3" y="6.5" width="18" height="13" rx="3.5" stroke="{fill}" stroke-width="2.2" fill="none"/>
        <line x1="8.2" y1="11.5" x2="8.2" y2="14.5" stroke="{fill}" stroke-width="2.4" stroke-linecap="round"/>
        <line x1="15.8" y1="11.5" x2="15.8" y2="14.5" stroke="{fill}" stroke-width="2.4" stroke-linecap="round"/>
        """
    elif icon_key == "sp_play":
        body = f"""
        <circle cx="12" cy="12" r="8.8" stroke="{fill}" stroke-width="2.1" fill="none"/>
        <polygon points="9.8,8 16.6,12 9.8,16" fill="{fill}"/>
        """
    elif icon_key == "lang":
        # Speech / audio language globe-wave
        body = f"""
        <path d="M4 5.5H20V16.2H11L6.5 20V16.2H4V5.5Z" stroke="{fill}" stroke-width="2.1" stroke-linejoin="round" fill="none"/>
        <line x1="8.5" y1="9.8" x2="15.5" y2="9.8" stroke="{fill}" stroke-width="2" stroke-linecap="round"/>
        <line x1="8.5" y1="13" x2="13.2" y2="13" stroke="{fill}" stroke-width="2" stroke-linecap="round"/>
        """
    elif icon_key == "sub":
        # Clean CC / Subtitles cinema frame
        body = f"""
        <rect x="2.5" y="5" width="19" height="14" rx="2.8" stroke="{fill}" stroke-width="2.1" fill="none"/>
        <line x1="6.5" y1="11.5" x2="11.5" y2="11.5" stroke="{fill}" stroke-width="2.2" stroke-linecap="round"/>
        <line x1="14" y1="11.5" x2="17.5" y2="11.5" stroke="{fill}" stroke-width="2.2" stroke-linecap="round"/>
        <line x1="6.5" y1="15" x2="14.5" y2="15" stroke="{fill}" stroke-width="2.2" stroke-linecap="round"/>
        """
    else:
        body = f'<circle cx="12" cy="12" r="7" fill="{fill}"/>'

    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 24 24">{defs}{body}</svg>'


# ---------------------------------------------------------------------------
# HTML Snippet Generators for the 3 Visual Styles
# ---------------------------------------------------------------------------
COMMON_CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body {
  background: transparent;
  margin: 0;
  padding: 0;
  -webkit-font-smoothing: antialiased;
  text-rendering: geometricPrecision;
}
.stage {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  height: 128px;
  padding: 0 10px;
  background: transparent;
}
.font-din {
  font-family: 'Bahnschrift', 'Segoe UI', 'Noto Sans SC', 'Microsoft YaHei', sans-serif;
  font-stretch: semi-condensed;
}
.font-cjk {
  font-family: 'Noto Sans SC', 'Microsoft YaHei', 'Bahnschrift', sans-serif;
}
"""


def build_badge_html(badge: dict, style: str) -> str:
    bid = badge["id"]
    label = html_lib.escape(badge["label"])
    sub = html_lib.escape(badge.get("sub", ""))
    tag_left = html_lib.escape(badge.get("tag_left", ""))
    accent = badge["accent"]
    accent2 = badge["accent2"]
    tier = badge.get("tier", "accent")
    icon_key = badge["icon"]
    is_cjk_main = has_cjk(badge["label"])
    is_cjk_sub = has_cjk(badge.get("sub", ""))
    main_font_cls = "font-cjk" if is_cjk_main else "font-din"
    sub_font_cls = "font-cjk" if is_cjk_sub else "font-din"

    # =========================================================================
    # STYLE 1: CINEMA GLASS (影院暗黑微光胶囊)
    # =========================================================================
    if style == "cinema-glass":
        icon_svg = get_icon_svg(icon_key, accent, accent2, size=42, uid=f"cg_{bid}")
        # Subtle metallic text for gold / prism tiers
        if tier == "gold":
            txt_style = "background: linear-gradient(180deg, #FFFDF5 0%, #FCE5A8 55%, #E6B84C 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent;"
            border_rgba = f"{accent}B8"
            glow = f"0 0 18px {accent}38, 0 6px 14px rgba(0,0,0,0.58), inset 0 1.5px 0 rgba(255,248,225,0.34)"
        elif tier == "prism":
            txt_style = "color: #FFFFFF;"
            border_rgba = f"{accent}AA"
            glow = f"0 0 18px {accent}34, 0 6px 14px rgba(0,0,0,0.58), inset 0 1.5px 0 rgba(255,255,255,0.26)"
        elif tier == "warn":
            txt_style = "color: #FFE4E6;"
            border_rgba = f"{accent}B0"
            glow = f"0 0 16px {accent}30, 0 6px 14px rgba(0,0,0,0.58), inset 0 1.5px 0 rgba(255,200,210,0.24)"
        else:
            txt_style = "color: #F8FAFC;"
            border_rgba = f"{accent}82"
            glow = f"0 0 14px {accent}22, 0 6px 14px rgba(0,0,0,0.55), inset 0 1.5px 0 rgba(255,255,255,0.22)"

        sub_html = ""
        if sub:
            sub_fs = "26px" if is_cjk_sub else "27px"
            sub_html = f"""
            <span style="width:2px;height:40px;background:linear-gradient(180deg,transparent,{accent}99,transparent);margin:0 16px;flex-shrink:0;"></span>
            <span class="{sub_font_cls}" style="font-size:{sub_fs};font-weight:700;letter-spacing:0.06em;color:{accent};line-height:1;white-space:nowrap;">{sub}</span>
            """

        main_fs = "44px" if is_cjk_main else "48px"
        return f"""
        <div class="stage" id="badge">
          <div style="
            position:relative;
            display:inline-flex;
            align-items:center;
            height:96px;
            padding:0 28px 0 22px;
            border-radius:26px;
            background:
              radial-gradient(ellipse 55% 90% at 14% 50%, {accent}2B 0%, transparent 72%),
              linear-gradient(180deg, rgba(255,255,255,0.10) 0%, rgba(255,255,255,0.02) 44%, rgba(0,0,0,0.0) 45%),
              linear-gradient(165deg, rgba(24,28,39,0.94) 0%, rgba(11,13,20,0.97) 100%);
            border: 2.2px solid {border_rgba};
            box-shadow: {glow};
          ">
            <span style="display:inline-flex;align-items:center;justify-content:center;margin-right:15px;filter:drop-shadow(0 0 8px {accent}55);flex-shrink:0;">
              {icon_svg}
            </span>
            <span class="{main_font_cls}" style="font-size:{main_fs};font-weight:700;letter-spacing:0.03em;line-height:1;white-space:nowrap;{txt_style}">{label}</span>
            {sub_html}
          </div>
        </div>
        """

    # =========================================================================
    # STYLE 2: FLOATING WORDMARK (纯品牌悬浮字标 — 无外框，全套统一高度与金属质感)
    # =========================================================================
    elif style == "floating-logo":
        # Determine signature gradient for floating letters
        if tier == "gold":
            grad_txt = "linear-gradient(180deg, #FFFDF2 0%, #F8DC88 52%, #D49B2A 100%)"
        elif tier == "prism":
            grad_txt = f"linear-gradient(135deg, #FFFFFF 0%, {accent} 58%, {accent2} 100%)"
        elif tier == "warn":
            grad_txt = "linear-gradient(180deg, #FFE4E6 0%, #FB7185 60%, #E11D48 100%)"
        elif badge["group"] in ("gsp", "ged") and badge["id"] in ("sp-netflix", "sp-hulu", "sp-bilibili", "sp-prime", "sp-disney", "sp-crunchy", "ed-imax-e", "ed-imax"):
            grad_txt = f"linear-gradient(180deg, #FFFFFF 0%, {accent} 82%)"
        else:
            grad_txt = "linear-gradient(180deg, #FFFFFF 0%, #E8EEF5 62%, #B4C0CF 100%)"

        shadow = f"drop-shadow(0 4px 8px rgba(0,0,0,0.88)) drop-shadow(0 0 14px {accent}30)"

        # Special iconic stacked / wide-tracked lockups for maximum beauty!
        if badge["group"] == "gr":
            # Sculptural cinema resolution wordmark: big numeral + crisp stacked micro label
            return f"""
            <div class="stage" id="badge">
              <div style="display:inline-flex;flex-direction:column;align-items:center;justify-content:center;padding:0 12px;filter:{shadow};">
                <span class="font-din" style="font-size:66px;font-weight:800;letter-spacing:0.02em;line-height:0.88;white-space:nowrap;background:{grad_txt};-webkit-background-clip:text;-webkit-text-fill-color:transparent;">{label}</span>
                <span class="font-din" style="font-size:21px;font-weight:700;letter-spacing:0.26em;margin-top:6px;line-height:1;color:{accent};white-space:nowrap;">{sub}</span>
              </div>
            </div>
            """

        if badge["id"] in ("ed-imax-e", "ed-imax"):
            sub_line = f'<span class="font-din" style="font-size:20px;font-weight:700;letter-spacing:0.34em;margin-top:6px;color:#93C5FD;line-height:1;">ENHANCED</span>' if sub else ""
            return f"""
            <div class="stage" id="badge">
              <div style="display:inline-flex;flex-direction:column;align-items:center;justify-content:center;padding:0 14px;filter:{shadow};">
                <span class="font-din" style="font-size:62px;font-weight:800;letter-spacing:0.22em;line-height:0.9;margin-right:-0.22em;background:linear-gradient(180deg,#FFFFFF 0%,#93C5FD 55%,#3B82F6 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;">IMAX</span>
                {sub_line}
              </div>
            </div>
            """

        if badge["group"] == "gfps":
            return f"""
            <div class="stage" id="badge">
              <div style="display:inline-flex;align-items:baseline;padding:0 10px;filter:{shadow};">
                <span class="font-din" style="font-size:68px;font-weight:800;letter-spacing:0.01em;line-height:0.9;background:{grad_txt};-webkit-background-clip:text;-webkit-text-fill-color:transparent;">{label}</span>
                <span class="font-din" style="font-size:26px;font-weight:700;letter-spacing:0.08em;margin-left:6px;color:{accent};line-height:1;">FPS</span>
              </div>
            </div>
            """

        # General floating emblem + wordmark (clean stacked if sub exists, single crisp row otherwise)
        icon_size = 56 if sub else 50
        icon_svg = get_icon_svg(icon_key, accent, accent2, size=icon_size, uid=f"fl_{bid}")

        if sub:
            main_fs = "46px" if is_cjk_main else "50px"
            sub_fs = "21px" if is_cjk_sub else "22px"
            text_block = f"""
            <div style="display:inline-flex;flex-direction:column;align-items:flex-start;justify-content:center;">
              <span class="{main_font_cls}" style="font-size:{main_fs};font-weight:800;letter-spacing:0.03em;line-height:0.96;white-space:nowrap;background:{grad_txt};-webkit-background-clip:text;-webkit-text-fill-color:transparent;">{label}</span>
              <span class="{sub_font_cls}" style="font-size:{sub_fs};font-weight:700;letter-spacing:0.16em;margin-top:6px;line-height:1;color:{accent};white-space:nowrap;">{sub}</span>
            </div>
            """
        else:
            main_fs = "50px" if is_cjk_main else "56px"
            text_block = f"""
            <span class="{main_font_cls}" style="font-size:{main_fs};font-weight:800;letter-spacing:0.04em;line-height:1;white-space:nowrap;background:{grad_txt};-webkit-background-clip:text;-webkit-text-fill-color:transparent;">{label}</span>
            """

        return f"""
        <div class="stage" id="badge">
          <div style="display:inline-flex;align-items:center;padding:0 12px;filter:{shadow};">
            <span style="display:inline-flex;align-items:center;justify-content:center;margin-right:15px;flex-shrink:0;">
              {icon_svg}
            </span>
            {text_block}
          </div>
        </div>
        """

    # =========================================================================
    # STYLE 3: STUDIO PRO TAG (高端极简双色块 — 监视器/专业工程风)
    # =========================================================================
    else:
        ink = contrast_ink(accent)
        # Left chamber shows high-contrast vector icon OR compact tag_left if resolution/fps/dv-profile
        use_text_left = badge["group"] in ("gr", "gdv", "gfps", "gc") or badge["id"] in ("aud-atmos-thd", "aud-atmos-ddp", "ed-imax-e")
        if use_text_left and tag_left:
            left_fs = "34px" if len(tag_left) <= 3 else "28px"
            left_cls = "font-cjk" if has_cjk(tag_left) else "font-din"
            left_content = f'<span class="{left_cls}" style="font-size:{left_fs};font-weight:800;letter-spacing:0.04em;color:{ink};line-height:1;white-space:nowrap;">{tag_left}</span>'
            left_pad = "0 20px"
            # For resolution/fps/channels/atmos combo, show the complementary text on the right!
            if badge["group"] == "gr":
                right_text = sub if (sub and sub != tag_left) else label
                right_is_cjk = has_cjk(right_text)
            elif badge["group"] == "gdv":
                # e.g., left=P7, right=DV FEL or DOLBY VISION
                right_text = label.replace(f" {tag_left}", "").replace(tag_left, "").strip()
                if right_text == "DV" or not right_text:
                    right_text = "DOLBY VISION"
                elif right_text.startswith("DV "):
                    right_text = right_text
                right_is_cjk = False
            elif badge["group"] == "gfps":
                right_text = label
                right_is_cjk = False
            elif badge["group"] == "gc":
                right_text = label
                right_is_cjk = False
            elif badge["id"] in ("aud-atmos-thd", "aud-atmos-ddp", "ed-imax-e"):
                right_text = sub
                right_is_cjk = False
            else:
                right_text = label
                right_is_cjk = is_cjk_main
        else:
            left_icon = get_icon_svg(icon_key, ink, ink, size=40, uid=f"sp_{bid}")
            left_content = f'<span style="display:inline-flex;align-items:center;justify-content:center;">{left_icon}</span>'
            left_pad = "0 18px"
            right_text = f"{label} {sub}".strip() if (sub and len(label) + len(sub) <= 10 and not has_cjk(sub)) else label
            right_is_cjk = has_cjk(right_text)

        right_cls = "font-cjk" if right_is_cjk else "font-din"
        right_fs = "40px" if right_is_cjk else "44px"
        # Special case for HDR prism icon in studio-pro so prism keeps colorful bars on dark tint!
        if icon_key == "prism" and not use_text_left:
            left_bg = "linear-gradient(160deg, #1E2433 0%, #10131C 100%)"
            left_icon = get_icon_svg(icon_key, accent, accent2, size=42, uid=f"sp_{bid}")
            left_content = f'<span style="display:inline-flex;align-items:center;justify-content:center;">{left_icon}</span>'
            divider = f"border-right: 2px solid {accent}88;"
        else:
            left_bg = f"linear-gradient(155deg, {accent} 0%, {accent2} 100%)"
            divider = ""

        return f"""
        <div class="stage" id="badge">
          <div style="
            display:inline-flex;
            align-items:stretch;
            height:90px;
            border-radius:16px;
            overflow:hidden;
            border: 2.2px solid {accent}CC;
            box-shadow: 0 6px 14px rgba(0,0,0,0.55), 0 0 12px {accent}22;
            background: #0F121A;
          ">
            <div style="
              display:inline-flex;
              align-items:center;
              justify-content:center;
              padding:{left_pad};
              min-width:74px;
              background:{left_bg};
              {divider}
              flex-shrink:0;
            ">
              {left_content}
            </div>
            <div style="
              display:inline-flex;
              align-items:center;
              justify-content:center;
              padding:0 24px 0 22px;
              background: linear-gradient(180deg, #191E2A 0%, #0E1118 100%);
            ">
              <span class="{right_cls}" style="font-size:{right_fs};font-weight:700;letter-spacing:0.04em;color:#F8FAFC;line-height:1;white-space:nowrap;">{right_text}</span>
            </div>
          </div>
        </div>
        """


# ---------------------------------------------------------------------------
# Clean Standalone SVG Exporter (mirrors the 3 visual styles in pure SVG)
# ---------------------------------------------------------------------------
def build_standalone_svg(badge: dict, style: str, measured_w: int) -> str:
    w = max(measured_w, 120)
    h = CANVAS_H
    bid = badge["id"]
    label = html_lib.escape(badge["label"])
    sub = html_lib.escape(badge.get("sub", ""))
    accent = badge["accent"]
    accent2 = badge["accent2"]
    icon_key = badge["icon"]
    font_fam = "'Noto Sans SC','Bahnschrift','Segoe UI',sans-serif" if has_cjk(badge["label"]) else "'Bahnschrift','Segoe UI',sans-serif"

    # Embed inner icon markup stripped of outer <svg>
    raw_icon = get_icon_svg(icon_key, accent, accent2, size=42, uid=f"s_{style}_{bid}")
    # Extract inner content after first > and before </svg>
    inner_icon = raw_icon[raw_icon.find(">") + 1 : raw_icon.rfind("</svg>")]

    if style == "cinema-glass":
        return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#181C27" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="#0B0D14" stop-opacity="0.98"/>
    </linearGradient>
    <linearGradient id="shine" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.14"/>
      <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect x="10" y="16" width="{w-20}" height="96" rx="26" fill="url(#bg)" stroke="{accent}" stroke-opacity="0.72" stroke-width="2.4"/>
  <rect x="11" y="17" width="{w-22}" height="44" rx="24" fill="url(#shine)"/>
  <g transform="translate(30,43) scale(1.75)">{inner_icon}</g>
  <text x="86" y="79" fill="#F8FAFC" font-family="{font_fam}" font-size="44" font-weight="700" letter-spacing="1.2">{label}{(' · ' + sub) if sub else ''}</text>
</svg>"""
    elif style == "floating-logo":
        return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <linearGradient id="txt" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="100%" stop-color="{accent}"/>
    </linearGradient>
  </defs>
  <g transform="translate(14,38) scale(2.1)">{inner_icon}</g>
  <text x="76" y="{66 if sub else 82}" fill="url(#txt)" font-family="{font_fam}" font-size="{46 if sub else 54}" font-weight="800" letter-spacing="1.5">{label}</text>
  {f'<text x="78" y="98" fill="{accent}" font-family="{font_fam}" font-size="22" font-weight="700" letter-spacing="3.5">{sub}</text>' if sub else ''}
</svg>"""
    else:
        ink = contrast_ink(accent)
        raw_icon_ink = get_icon_svg(icon_key, ink, ink, size=40, uid=f"si_{bid}")
        inner_icon_ink = raw_icon_ink[raw_icon_ink.find(">") + 1 : raw_icon_ink.rfind("</svg>")]
        return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <linearGradient id="lbg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{accent}"/>
      <stop offset="100%" stop-color="{accent2}"/>
    </linearGradient>
    <clipPath id="clip"><rect x="10" y="19" width="{w-20}" height="90" rx="16"/></clipPath>
  </defs>
  <g clip-path="url(#clip)">
    <rect x="10" y="19" width="{w-20}" height="90" fill="#131722"/>
    <rect x="10" y="19" width="76" height="90" fill="url(#lbg)"/>
    <g transform="translate(27,44) scale(1.7)">{inner_icon_ink}</g>
  </g>
  <rect x="10" y="19" width="{w-20}" height="90" rx="16" fill="none" stroke="{accent}" stroke-width="2.4"/>
  <text x="108" y="79" fill="#F8FAFC" font-family="{font_fam}" font-size="42" font-weight="700" letter-spacing="1.2">{label}</text>
</svg>"""


# ---------------------------------------------------------------------------
# Batch Render Engine (fast single-browser session across all 324 badges!)
# ---------------------------------------------------------------------------
def render_all():
    out_png_root = ROOT / "assets" / "png"
    out_svg_root = ROOT / "assets" / "svg"
    for st in STYLES:
        (out_png_root / st).mkdir(parents=True, exist_ok=True)
        (out_svg_root / st).mkdir(parents=True, exist_ok=True)

    measured_widths = {st: {} for st in STYLES}

    with sync_playwright() as p:
        exe_candidates = [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        ]
        exe = next((x for x in exe_candidates if os.path.exists(x)), None)
        browser = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
        page = browser.new_page(viewport={"width": 1400, "height": CANVAS_H}, device_scale_factor=1)

        for st in STYLES:
            print(f"Rendering style: {st} ({len(BADGES)} badges)...")
            # Build a single multi-badge page per style? Even cleaner & faster: reuse one page with innerHTML swap!
            page.set_content(f"<!doctype html><html><head><meta charset='utf-8'><style>{COMMON_CSS}</style></head><body><div id='mount'></div></body></html>")
            mount = page.locator("#mount")

            for idx, b in enumerate(BADGES):
                snippet = build_badge_html(b, st)
                page.evaluate("(html) => { document.getElementById('mount').innerHTML = html; }", snippet)
                el = page.locator("#badge")
                box = el.bounding_box()
                w = int(math.ceil(box["width"]))
                measured_widths[st][b["id"]] = w

                png_path = out_png_root / st / f"{b['id']}.png"
                el.screenshot(path=str(png_path), omit_background=True)

                # Save standalone SVG copy
                svg_path = out_svg_root / st / f"{b['id']}.svg"
                svg_path.write_text(build_standalone_svg(b, st, w), encoding="utf-8")

            print(f"  -> Done {st}: {len(BADGES)} PNGs + {len(BADGES)} SVGs")

        browser.close()

    # Save width metadata
    (ROOT / "assets" / "dimensions.json").write_text(
        json.dumps(measured_widths, indent=2), encoding="utf-8"
    )
    print("All 3 styles rendered successfully! Total PNGs:", len(STYLES) * len(BADGES))


if __name__ == "__main__":
    render_all()
