"""
CineBadges — Style 5: Signature Art (影院典藏艺术版)
Zero-template, family-by-family individually art-directed cinema logos!
Every single badge fills 85-95% of vertical canvas height with bespoke typography,
mixed weights (ultra-bold + hairline, wide + condensed, knockout blocks, superscripts),
lush prismatic/metallic shading, and authentic cinema brand silhouettes.

Renders crisp 144px-height transparent RGBA PNGs + clean standalone SVGs.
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
CANVAS_H = 180
TARGET_H = 128

# Shared SVG <defs> with lush studio-grade gradients & glow filters
SHARED_DEFS = """
<svg width="0" height="0" style="position:absolute;width:0;height:0;overflow:hidden">
  <defs>
    <linearGradient id="sg-gold" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FFF7D1"/>
      <stop offset="45%" stop-color="#F6C851"/>
      <stop offset="100%" stop-color="#C88212"/>
    </linearGradient>
    <linearGradient id="sg-prism-h" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#FF3B5C"/>
      <stop offset="22%" stop-color="#FF9F1C"/>
      <stop offset="46%" stop-color="#FFE66D"/>
      <stop offset="68%" stop-color="#2EC4B6"/>
      <stop offset="86%" stop-color="#3A86FF"/>
      <stop offset="100%" stop-color="#C77DFF"/>
    </linearGradient>
    <linearGradient id="sg-prism-diag" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FF4D6D"/>
      <stop offset="28%" stop-color="#FFB703"/>
      <stop offset="56%" stop-color="#38D39F"/>
      <stop offset="82%" stop-color="#38BDF8"/>
      <stop offset="100%" stop-color="#C084FC"/>
    </linearGradient>
    <linearGradient id="sg-blue-bd" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#38BDF8"/>
      <stop offset="55%" stop-color="#0284C7"/>
      <stop offset="100%" stop-color="#1D4ED8"/>
    </linearGradient>
    <linearGradient id="sg-dts-orange" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FFD166"/>
      <stop offset="50%" stop-color="#F77F00"/>
      <stop offset="100%" stop-color="#D62828"/>
    </linearGradient>
    <linearGradient id="sg-dv-violet" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="45%" stop-color="#E9D5FF"/>
      <stop offset="100%" stop-color="#A855F7"/>
    </linearGradient>
    <linearGradient id="sg-silver" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="65%" stop-color="#E2E8F0"/>
      <stop offset="100%" stop-color="#94A3B8"/>
    </linearGradient>
    <linearGradient id="sg-emerald" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#6EE7B7"/>
      <stop offset="55%" stop-color="#10B981"/>
      <stop offset="100%" stop-color="#047857"/>
    </linearGradient>
    <linearGradient id="sg-vivid" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#FF5E9C"/>
      <stop offset="50%" stop-color="#FFB347"/>
      <stop offset="100%" stop-color="#38BDF8"/>
    </linearGradient>
    <linearGradient id="sg-crimson" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FF6B81"/>
      <stop offset="100%" stop-color="#BE123C"/>
    </linearGradient>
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
.wrap {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  height: 180px;
  padding: 0 24px;
  background: transparent;
  filter: drop-shadow(0 2px 4px rgba(0,0,0,0.45));
}
.f-wide { font-family: 'Arial Black', 'Gill Sans Ultra Bold', 'Segoe UI Black', 'Bahnschrift', sans-serif; }
.f-din  { font-family: 'Bahnschrift', 'Segoe UI', sans-serif; }
.f-gill { font-family: 'Gill Sans MT', 'Segoe UI', sans-serif; }
.f-imp  { font-family: 'Impact', 'Bahnschrift', sans-serif; }
.f-serif { font-family: 'Georgia', 'Source Han Serif SC Heavy', serif; }
.f-cjk  { font-family: 'Noto Sans SC', 'Microsoft YaHei', sans-serif; }
.f-cjk-serif { font-family: 'Source Han Serif SC Heavy', 'Noto Serif SC', 'SimSun', serif; }
"""


# ---------------------------------------------------------------------------
# Sculptural Reusable Sub-Marks (Hand-Drawn Vector Art)
# ---------------------------------------------------------------------------
def svg_dolby_dd(h=54, fill="#FFFFFF"):
    w = int(round(h * 1.38))
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 76 54" fill="none" xmlns="http://www.w3.org/2000/svg">
      <path d="M2 3H17C30.5 3 36.5 13 36.5 27C36.5 41 30.5 51 17 51H2V3Z" fill="{fill}"/>
      <path d="M74 3H59C45.5 3 39.5 13 39.5 27C39.5 41 45.5 51 59 51H74V3Z" fill="{fill}"/>
    </svg>"""


def svg_dts_rings(h=54):
    """Iconic 3D stacked elliptical luminous orange acoustic rings (DTS-HD / DTS)."""
    w = int(round(h * 1.48))
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 88 58" fill="none" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <linearGradient id="rg" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stop-color="#FFE082"/>
          <stop offset="48%" stop-color="#FF8C00"/>
          <stop offset="100%" stop-color="#D84315"/>
        </linearGradient>
      </defs>
      <ellipse cx="44" cy="45" rx="38" ry="8.5" stroke="url(#rg)" stroke-width="3.4" opacity="0.65"/>
      <ellipse cx="44" cy="36.5" rx="39" ry="8.8" stroke="url(#rg)" stroke-width="3.6" opacity="0.80"/>
      <ellipse cx="44" cy="28" rx="40" ry="9" stroke="url(#rg)" stroke-width="3.8" opacity="0.92"/>
      <ellipse cx="44" cy="19.5" rx="39" ry="8.8" stroke="url(#rg)" stroke-width="3.8"/>
      <ellipse cx="44" cy="11.5" rx="36" ry="7.8" stroke="#FFE599" stroke-width="3.2"/>
    </svg>"""


def svg_hdr_ribbon(h=66):
    """Lush overlapping spectral wave ribbon (HDR10+)."""
    w = int(round(h * 1.35))
    bars = [
        (4, 20, 9, 34, "#D9264E"),
        (13, 15, 9, 44, "#F45B2A"),
        (22, 11, 9, 52, "#F7981D"),
        (31, 8, 9, 58, "#FCD12A"),
        (40, 5, 9, 64, "#7ED957"),
        (49, 8, 9, 58, "#1EC8B8"),
        (58, 12, 9, 50, "#2B8CFF"),
        (67, 17, 9, 40, "#8E5BFF"),
    ]
    rects = "".join(
        f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="3.2" fill="{c}" opacity="0.94"/>'
        for x, y, bw, bh, c in bars
    )
    return f'<svg width="{w}" height="{h}" viewBox="0 0 82 74" xmlns="http://www.w3.org/2000/svg">{rects}</svg>'


def svg_hdr_star(h=62):
    """Sculptural 6-petal luminous prismatic light-burst star (HDR10 / HDR)."""
    petals = [
        (0, "#FF4D6D"),
        (60, "#FF9F1C"),
        (120, "#FFE066"),
        (180, "#2EC4B6"),
        (240, "#3A86FF"),
        (300, "#B5179E"),
    ]
    g = "".join(
        f'<ellipse cx="36" cy="16" rx="8.5" ry="17" fill="{c}" opacity="0.92" transform="rotate({deg} 36 36)"/>'
        for deg, c in petals
    )
    return f'<svg width="{h}" height="{h}" viewBox="0 0 72 72" xmlns="http://www.w3.org/2000/svg">{g}<circle cx="36" cy="36" r="7" fill="#FFFFFF" opacity="0.88"/></svg>'


def svg_bluray_swoosh(h=52):
    """Iconic flowing Blu-ray curved 'b' & optical disc arc."""
    w = int(round(h * 1.45))
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 92 64" fill="none" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <linearGradient id="bdg" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stop-color="#60D5FF"/>
          <stop offset="50%" stop-color="#0EA5E9"/>
          <stop offset="100%" stop-color="#1D4ED8"/>
        </linearGradient>
      </defs>
      <path d="M27 8C34 8 36 12 33 21L27 38C25 43 32 45 43 44C56 43 66 36 66 28C66 22 57 19 45 20L49 11C67 10 81 17 81 28C81 42 62 54 36 55C18 56 8 49 12 37L21 12C22 9 24 8 27 8Z" fill="url(#bdg)"/>
      <path d="M9 52C26 60 64 59 84 44" stroke="#38BDF8" stroke-width="4.5" stroke-linecap="round"/>
    </svg>"""


def svg_surround_dome(ch_text: str, accent: str, height_dots: int = 0):
    """Sculptural acoustic surround headphone/dome arching around channel numerals!"""
    is_spatial = height_dots > 0
    dots = ""
    if is_spatial:
        dots = (
            f'<circle cx="44" cy="14" r="5" fill="{accent}"/>'
            f'<circle cx="96" cy="14" r="5" fill="{accent}"/>'
            f'<circle cx="70" cy="7" r="4" fill="#FFFFFF" opacity="0.9"/>'
        )
    fs = 34 if len(ch_text) > 3 else 42
    return f"""
    <svg width="146" height="106" viewBox="0 0 140 102" fill="none" xmlns="http://www.w3.org/2000/svg">
      {dots}
      <!-- Outer surround arch -->
      <path d="M22 76C22 44 43 22 70 22C97 22 118 44 118 76" stroke="#FFFFFF" stroke-width="6.5" stroke-linecap="round"/>
      <!-- Inner sound wave arcs -->
      <path d="M32 75C32 51 49 34 70 34C91 34 108 51 108 75" stroke="{accent}" stroke-width="3.2" stroke-linecap="round" opacity="0.82"/>
      <!-- Left & Right driver pods -->
      <rect x="8" y="60" width="12" height="30" rx="6" fill="{accent}"/>
      <rect x="23" y="54" width="9" height="38" rx="4.5" fill="#FFFFFF"/>
      <rect x="120" y="60" width="12" height="30" rx="6" fill="{accent}"/>
      <rect x="108" y="54" width="9" height="38" rx="4.5" fill="#FFFFFF"/>
      <!-- Channel number nestled cleanly inside dome -->
      <text x="70" y="83" text-anchor="middle" fill="#FFFFFF" font-family="Bahnschrift, Arial Black, sans-serif" font-size="{fs}" font-weight="800" letter-spacing="0.5">{ch_text}</text>
    </svg>
    """


# ---------------------------------------------------------------------------
# Individual Art-Directed Badge Builders (Bespoke per family & flagship!)
# ---------------------------------------------------------------------------
def render_signature_html(badge: dict) -> str:
    bid = badge["id"]
    grp = badge["group"]
    accent = badge["accent"]
    accent2 = badge["accent2"]

    # =========================================================================
    # 1. RESOLUTION — Sculptural Blu-ray Slipcover / Broadcast Stamp Wordmarks
    # =========================================================================
    if bid == "res-8k":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;flex-direction:column;align-items:center;line-height:0.86;">
            <div class="f-wide" style="font-size:84px;letter-spacing:-0.04em;display:flex;align-items:baseline;">
              <span style="color:#FFFFFF;">8</span>
              <span style="background:linear-gradient(135deg,#FF5E7E 0%,#FCD34D 45%,#38BDF8 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;margin-left:1px;">K</span>
            </div>
            <div class="f-din" style="font-size:21px;font-weight:700;letter-spacing:0.24em;margin-right:-0.24em;margin-top:6px;color:#F8FAFC;">ULTRA HD</div>
          </div>
        </div>"""

    if bid == "res-4k":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;flex-direction:column;align-items:center;line-height:0.86;">
            <div class="f-wide" style="font-size:84px;letter-spacing:-0.04em;display:flex;align-items:baseline;">
              <span style="color:#FFFFFF;">4</span>
              <span style="background:linear-gradient(180deg,#FFF5B8 0%,#F5C451 55%,#D97706 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;margin-left:1px;">K</span>
            </div>
            <div class="f-din" style="font-size:21px;font-weight:700;letter-spacing:0.22em;margin-right:-0.22em;margin-top:6px;color:#FDE68A;">ULTRA HD</div>
          </div>
        </div>"""

    if bid == "res-2k":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;flex-direction:column;align-items:center;line-height:0.86;">
            <div class="f-wide" style="font-size:82px;letter-spacing:-0.03em;display:flex;align-items:baseline;">
              <span style="color:#FFFFFF;">2</span>
              <span style="background:linear-gradient(180deg,#BAE6FD 0%,#38BDF8 60%,#6366F1 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;margin-left:1px;">K</span>
            </div>
            <div class="f-din" style="font-size:21px;font-weight:700;letter-spacing:0.26em;margin-right:-0.26em;margin-top:6px;color:#BAE6FD;">QUAD HD</div>
          </div>
        </div>"""

    if bid in ("res-1080p", "res-720p", "res-576p", "res-480p", "res-360p"):
        num_map = {
            "res-1080p": ("1080", "FULL", "HD", "#FFFFFF", "#38BDF8"),
            "res-720p":  ("720",  "READY", "HD", "#F1F5F9", "#94A3B8"),
            "res-576p":  ("576",  "PAL", "SD", "#CBD5E1", "#94A3B8"),
            "res-480p":  ("480",  "NTSC", "SD", "#CBD5E1", "#78716C"),
            "res-360p":  ("360",  "LOW", "LD", "#94A3B8", "#64748B"),
        }
        num, sub1, sub2, c1, c2 = num_map[bid]
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;flex-direction:column;align-items:center;line-height:0.84;">
            <div class="f-wide" style="font-size:66px;letter-spacing:-0.02em;color:{c1};">{num}<span style="font-size:38px;color:{c2};margin-left:2px;">p</span></div>
            <div class="f-din" style="display:flex;align-items:center;gap:6px;margin-top:7px;">
              <span style="font-size:24px;font-weight:700;letter-spacing:0.12em;color:{c1};">{sub1}</span>
              <span style="font-size:21px;font-weight:800;padding:2px 8px;border:2.2px solid {c2};border-radius:6px;color:{c2};line-height:1;">{sub2}</span>
            </div>
          </div>
        </div>"""

    # =========================================================================
    # 2. SOURCE & RELEASE — Authentic Disc Plaques, Swooshes & Master Seals
    # =========================================================================
    if bid == "src-uhd-remux":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;flex-direction:column;align-items:center;">
            <div style="display:flex;align-items:center;gap:0;border-radius:10px;overflow:hidden;border:2.5px solid #38BDF8;">
              <span class="f-wide" style="background:linear-gradient(135deg,#0EA5E9,#2563EB);color:#FFFFFF;font-size:38px;padding:4px 16px;letter-spacing:0.06em;line-height:1;">ULTRA HD</span>
              <span class="f-wide" style="background:linear-gradient(135deg,#FFF3B0,#F5C451);color:#090D16;font-size:38px;padding:4px 16px;letter-spacing:0.06em;line-height:1;">REMUX</span>
            </div>
            <div style="display:flex;align-items:center;gap:10px;margin-top:7px;">
              <span style="width:28px;height:2px;background:linear-gradient(90deg,transparent,#F5C451);"></span>
              <span class="f-gill" style="font-size:21px;font-weight:700;font-style:italic;letter-spacing:0.16em;color:#E2E8F0;">LOSSLESS MASTER</span>
              <span style="width:28px;height:2px;background:linear-gradient(90deg,#F5C451,transparent);"></span>
            </div>
          </div>
        </div>"""

    if bid == "src-remux":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:12px;">
            <svg width="58" height="58" viewBox="0 0 60 60" fill="none">
              <defs><linearGradient id="rmg" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#60D5FF"/><stop offset="100%" stop-color="#2563EB"/></linearGradient></defs>
              <polygon points="30,3 57,30 30,57 3,30" stroke="url(#rmg)" stroke-width="4.5" fill="rgba(14,165,233,0.14)"/>
              <circle cx="30" cy="30" r="11" fill="url(#rmg)"/>
              <circle cx="30" cy="30" r="4.5" fill="#0A0E17"/>
            </svg>
            <div style="display:flex;flex-direction:column;line-height:0.9;">
              <span class="f-wide" style="font-size:58px;letter-spacing:0.05em;background:linear-gradient(180deg,#FFFFFF 0%,#BAE6FD 65%,#38BDF8 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;">REMUX</span>
              <span class="f-din" style="font-size:19px;font-weight:700;letter-spacing:0.28em;color:#7DD3FC;margin-top:5px;">BLU-RAY LOSSLESS</span>
            </div>
          </div>
        </div>"""

    if bid == "src-uhd-bdmv":
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:14px;">
            {svg_bluray_swoosh(66)}
            <div style="display:flex;flex-direction:column;line-height:0.92;">
              <div style="display:flex;align-items:center;gap:10px;">
                <span class="f-wide" style="font-size:48px;color:#FFFFFF;letter-spacing:0.03em;">UHD BDMV</span>
                <span class="f-cjk" style="font-size:26px;font-weight:900;background:linear-gradient(135deg,#FDE68A,#F59E0B);color:#0B0E16;padding:4px 10px;border-radius:6px;line-height:1;">原盘</span>
              </div>
              <span class="f-gill" style="font-size:20px;font-style:italic;font-weight:700;letter-spacing:0.14em;color:#60D5FF;margin-top:5px;">COMPLETE 4K DISC</span>
            </div>
          </div>
        </div>"""

    if bid == "src-bdmv":
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:12px;">
            {svg_bluray_swoosh(62)}
            <div style="display:flex;flex-direction:column;line-height:0.92;">
              <div style="display:flex;align-items:center;gap:10px;">
                <span class="f-wide" style="font-size:50px;color:#FFFFFF;letter-spacing:0.04em;">BDMV</span>
                <span class="f-cjk" style="font-size:26px;font-weight:900;background:linear-gradient(135deg,#60D5FF,#2563EB);color:#FFFFFF;padding:4px 10px;border-radius:6px;line-height:1;">原盘</span>
              </div>
              <span class="f-gill" style="font-size:19px;font-style:italic;font-weight:700;letter-spacing:0.16em;color:#93C5FD;margin-top:5px;">BLU-RAY DISC IMAGE</span>
            </div>
          </div>
        </div>"""

    if bid == "src-uhd-bluray":
        # Authentic Ultra HD Blu-ray blue plaque + italic Blu-ray underneath!
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;flex-direction:column;align-items:center;">
            <div class="f-wide" style="background:linear-gradient(180deg,#1CB5F0 0%,#0284C7 100%);color:#06121E;font-size:44px;padding:6px 22px;border-radius:10px;letter-spacing:0.04em;line-height:1;box-shadow:inset 0 2px 0 rgba(255,255,255,0.45);">ULTRA HD</div>
            <div class="f-gill" style="font-size:38px;font-weight:700;font-style:italic;letter-spacing:0.04em;color:#FFFFFF;margin-top:4px;line-height:1;">Blu-ray</div>
          </div>
        </div>"""

    if bid == "src-bluray":
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;flex-direction:column;align-items:center;">
            {svg_bluray_swoosh(62)}
            <div class="f-gill" style="font-size:28px;font-weight:700;font-style:italic;letter-spacing:0.05em;color:#38BDF8;margin-top:2px;line-height:1;">Blu-ray Disc</div>
          </div>
        </div>"""

    if bid in ("src-web-dl", "src-webrip"):
        tag = "DL" if bid == "src-web-dl" else "RIP"
        c_top = "#2DD4BF" if bid == "src-web-dl" else "#38BDF8"
        c_bot = "#0D9488" if bid == "src-web-dl" else "#0284C7"
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:8px;">
            <svg width="46" height="58" viewBox="0 0 46 58" fill="none">
              <path d="M12 18C20 10 34 10 42 18" stroke="{c_top}" stroke-width="4.5" stroke-linecap="round"/>
              <path d="M17 28C22 23 32 23 37 28" stroke="{c_top}" stroke-width="4.5" stroke-linecap="round" opacity="0.82"/>
              <circle cx="27" cy="40" r="6" fill="#FFFFFF"/>
            </svg>
            <span class="f-wide" style="font-size:62px;color:#FFFFFF;letter-spacing:0.02em;line-height:1;">WEB</span>
            <span class="f-wide" style="background:linear-gradient(135deg,{c_top},{c_bot});color:#041517;font-size:52px;padding:6px 15px;border-radius:12px;line-height:1;letter-spacing:0.03em;">{tag}</span>
          </div>
        </div>"""

    if bid == "src-hdtv":
        # Stylized slanted luminous green-lime broadcast emblem (refined HDTV!)
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <div style="position:relative;background:linear-gradient(135deg,#D9F99D 0%,#84CC16 55%,#16A34A 100%);padding:8px 18px;border-radius:12px;transform:skewX(-10deg);box-shadow:inset 0 2px 0 rgba(255,255,255,0.5);">
              <span class="f-wide" style="display:inline-block;transform:skewX(10deg);font-size:52px;color:#0A1806;line-height:1;letter-spacing:0.02em;">HD</span>
            </div>
            <div style="display:flex;flex-direction:column;line-height:0.9;">
              <span class="f-wide" style="font-size:56px;color:#FFFFFF;letter-spacing:0.04em;">TV</span>
              <span class="f-din" style="font-size:17px;font-weight:700;letter-spacing:0.24em;color:#A3E635;margin-top:3px;">BROADCAST</span>
            </div>
          </div>
        </div>"""

    if bid == "src-hdrip":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:baseline;gap:4px;">
            <span class="f-wide" style="font-size:66px;background:linear-gradient(180deg,#FEF08A,#F59E0B);-webkit-background-clip:text;-webkit-text-fill-color:transparent;line-height:1;">HD</span>
            <span class="f-din" style="font-size:58px;font-weight:700;color:#FFFFFF;letter-spacing:0.04em;line-height:1;">RIP</span>
          </div>
        </div>"""

    if bid == "src-dvd":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;flex-direction:column;align-items:center;">
            <span class="f-wide" style="font-size:54px;font-style:italic;letter-spacing:0.06em;color:#FFFFFF;line-height:0.86;">DVD</span>
            <svg width="118" height="24" viewBox="0 0 118 24" fill="none" style="margin-top:2px;">
              <ellipse cx="59" cy="11" rx="54" ry="8.5" fill="#E2E8F0"/>
              <ellipse cx="59" cy="11" rx="18" ry="3.2" fill="#0B0F19"/>
            </svg>
            <span class="f-din" style="font-size:16px;font-weight:700;letter-spacing:0.28em;color:#CBD5E1;margin-top:2px;">VIDEO RIP</span>
          </div>
        </div>"""

    if bid == "src-cam":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:12px;border:3px solid #FB7185;border-radius:12px;padding:8px 18px;background:rgba(190,18,60,0.22);">
            <svg width="40" height="40" viewBox="0 0 40 40" fill="none">
              <path d="M20 4L37 35H3L20 4Z" stroke="#FB7185" stroke-width="3.5" stroke-linejoin="round" fill="rgba(251,113,133,0.18)"/>
              <rect x="18" y="15" width="4" height="10" rx="2" fill="#FFE4E6"/>
              <circle cx="20" cy="30" r="2.4" fill="#FFE4E6"/>
            </svg>
            <span class="f-wide" style="font-size:46px;color:#FFE4E6;letter-spacing:0.05em;line-height:1;">CAM·TS</span>
          </div>
        </div>"""

    # =========================================================================
    # 3. DYNAMIC RANGE & HDR — Explosive Prismatic Ribbons, Stars & Official Dolby
    # =========================================================================
    if bid in ("vis-dv-hdr10p", "vis-dv-hdr10"):
        hdr_t = "HDR10+" if bid == "vis-dv-hdr10p" else "HDR10"
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:14px;">
            <div style="display:flex;flex-direction:column;align-items:center;">
              <div style="display:flex;align-items:center;gap:8px;">
                {svg_dolby_dd(44, "#FFFFFF")}
                <span class="f-gill" style="font-size:48px;font-weight:700;color:#FFFFFF;letter-spacing:-0.01em;line-height:0.9;">Dolby</span>
              </div>
              <span class="f-din" style="font-size:21px;font-weight:700;letter-spacing:0.32em;margin-right:-0.32em;color:#E9D5FF;margin-top:4px;">VISION</span>
            </div>
            <span style="width:2.5px;height:68px;background:linear-gradient(180deg,transparent,rgba(255,255,255,0.55),transparent);"></span>
            <div style="display:flex;align-items:center;gap:8px;">
              {svg_hdr_star(54)}
              <span class="f-wide" style="font-size:48px;background:linear-gradient(90deg,#FFFFFF 0%,#FDE68A 55%,#FB923C 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;letter-spacing:0.02em;line-height:1;">{hdr_t}</span>
            </div>
          </div>
        </div>"""

    if bid == "vis-dv":
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;flex-direction:column;align-items:center;">
            <div style="display:flex;align-items:center;gap:10px;">
              {svg_dolby_dd(50, "#FFFFFF")}
              <span class="f-gill" style="font-size:58px;font-weight:700;color:#FFFFFF;letter-spacing:-0.01em;line-height:0.88;">Dolby</span>
            </div>
            <span class="f-din" style="font-size:24px;font-weight:700;letter-spacing:0.38em;margin-right:-0.38em;background:linear-gradient(90deg,#E9D5FF,#FFFFFF,#C084FC);-webkit-background-clip:text;-webkit-text-fill-color:transparent;margin-top:6px;">VISION</span>
          </div>
        </div>"""

    if bid == "vis-hdr10p":
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            {svg_hdr_ribbon(74)}
            <div style="display:flex;align-items:baseline;">
              <span class="f-din" style="font-size:74px;font-weight:700;letter-spacing:0.06em;color:#FFFFFF;line-height:1;">HDR</span>
              <span class="f-wide" style="font-size:50px;margin-left:4px;background:linear-gradient(135deg,#FF5E7E 0%,#FCD34D 45%,#2EC4B6 80%,#818CF8 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;line-height:1;">10+</span>
            </div>
          </div>
        </div>"""

    if bid == "vis-hdr-vivid":
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:12px;">
            <svg width="64" height="64" viewBox="0 0 64 64" fill="none">
              <defs><linearGradient id="vvg" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#FF4D8D"/><stop offset="50%" stop-color="#FFB703"/><stop offset="100%" stop-color="#38BDF8"/></linearGradient></defs>
              <path d="M8 46C18 14 44 10 56 26C48 44 26 54 8 46Z" stroke="url(#vvg)" stroke-width="5.5" fill="rgba(255,94,156,0.12)"/>
              <path d="M18 38C25 22 40 20 48 28" stroke="#FFFFFF" stroke-width="3.5" stroke-linecap="round"/>
            </svg>
            <div style="display:flex;flex-direction:column;line-height:0.92;">
              <div style="display:flex;align-items:baseline;gap:6px;">
                <span class="f-din" style="font-size:58px;font-weight:700;color:#FFFFFF;letter-spacing:0.05em;">HDR</span>
                <span class="f-wide" style="font-size:44px;font-style:italic;background:linear-gradient(90deg,#FF6B9D,#FCD34D,#38BDF8);-webkit-background-clip:text;-webkit-text-fill-color:transparent;">Vivid</span>
              </div>
              <span class="f-cjk" style="font-size:20px;font-weight:700;letter-spacing:0.22em;color:#FBCFE8;margin-top:4px;">菁彩 HDR</span>
            </div>
          </div>
        </div>"""

    if bid == "vis-hdr10":
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:12px;">
            {svg_hdr_star(66)}
            <div style="display:flex;align-items:baseline;">
              <span class="f-din" style="font-size:74px;font-weight:700;letter-spacing:0.06em;color:#FFFFFF;line-height:1;">HDR</span>
              <span class="f-wide" style="font-size:48px;margin-left:4px;background:linear-gradient(135deg,#FCD34D 0%,#FB923C 55%,#F43F5E 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;line-height:1;">10</span>
            </div>
          </div>
        </div>"""

    if bid == "vis-hlg":
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <svg width="56" height="58" viewBox="0 0 56 58" fill="none">
              <path d="M6 48C14 46 22 36 28 24C34 12 42 8 50 8" stroke="#34D399" stroke-width="5.5" stroke-linecap="round"/>
              <path d="M6 48H50" stroke="#38BDF8" stroke-width="3" stroke-linecap="round" opacity="0.6"/>
              <circle cx="28" cy="24" r="5" fill="#FFFFFF"/>
            </svg>
            <div style="display:flex;flex-direction:column;line-height:0.88;">
              <span class="f-wide" style="font-size:62px;background:linear-gradient(90deg,#FFFFFF,#6EE7B7);-webkit-background-clip:text;-webkit-text-fill-color:transparent;letter-spacing:0.04em;">HLG</span>
              <span class="f-din" style="font-size:18px;font-weight:700;letter-spacing:0.22em;color:#6EE7B7;margin-top:4px;">HYBRID LOG-GAMMA</span>
            </div>
          </div>
        </div>"""

    if bid == "vis-hdr":
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:12px;">
            {svg_hdr_star(66)}
            <span class="f-din" style="font-size:76px;font-weight:700;letter-spacing:0.07em;color:#FFFFFF;line-height:1;">HDR</span>
          </div>
        </div>"""

    if bid == "vis-3d":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:8px;">
            <span class="f-wide" style="font-size:84px;line-height:0.9;color:#FFFFFF;text-shadow:-5px 0 0 #22D3EE, 5px 0 0 #F43F5E;letter-spacing:0.04em;">3D</span>
            <div style="display:flex;flex-direction:column;line-height:1;margin-left:6px;">
              <span class="f-din" style="font-size:22px;font-weight:800;color:#22D3EE;letter-spacing:0.12em;">STEREO</span>
              <span class="f-din" style="font-size:22px;font-weight:800;color:#FB7185;letter-spacing:0.12em;">MVC</span>
            </div>
          </div>
        </div>"""

    if bid == "vis-sdr":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;flex-direction:column;align-items:center;line-height:0.86;">
            <span class="f-din" style="font-size:74px;font-weight:700;letter-spacing:0.08em;margin-right:-0.08em;color:#E2E8F0;">SDR</span>
            <span class="f-din" style="font-size:15px;font-weight:600;letter-spacing:0.14em;color:#94A3B8;margin-top:6px;">STANDARD DYNAMIC RANGE</span>
          </div>
        </div>"""

    # =========================================================================
    # 4. DOLBY VISION PROFILES — Official Dolby Vision + Glowing Superscript P7/P8/P5
    # =========================================================================
    if grp == "gdv":
        cfg = {
            "dv-p7-fel": ("P7", "FEL", "linear-gradient(135deg,#FF5E9C 0%,#FCD34D 50%,#38BDF8 100%)", "#FDE68A"),
            "dv-p7-mel": ("P7", "MEL", "linear-gradient(135deg,#E879F9 0%,#818CF8 100%)", "#E9D5FF"),
            "dv-p7":     ("P7", "",    "linear-gradient(135deg,#FCD34D 0%,#34D399 55%,#C084FC 100%)", "#E9D5FF"),
            "dv-p8":     ("P8", "",    "linear-gradient(180deg,#FFFFFF 0%,#C4B5FD 100%)", "#DDD6FE"),
            "dv-p5":     ("P5", "",    "linear-gradient(180deg,#FFFFFF 0%,#7DD3FC 100%)", "#BAE6FD"),
            "dv-p4":     ("P4", "",    "linear-gradient(180deg,#E2E8F0 0%,#94A3B8 100%)", "#CBD5E1"),
        }
        pnum, layer, pgrad, lcol = cfg[bid]
        layer_badge = f'<span class="f-wide" style="font-size:21px;background:{pgrad};color:#0A0D16;padding:3px 9px;border-radius:6px;letter-spacing:0.06em;margin-top:4px;line-height:1;">{layer}</span>' if layer else ""
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:flex-start;gap:10px;">
            <div style="display:flex;flex-direction:column;align-items:center;">
              <div style="display:flex;align-items:center;gap:9px;">
                {svg_dolby_dd(48, "#FFFFFF")}
                <span class="f-gill" style="font-size:54px;font-weight:700;color:#FFFFFF;letter-spacing:-0.01em;line-height:0.9;">Dolby</span>
              </div>
              <span class="f-din" style="font-size:22px;font-weight:700;letter-spacing:0.34em;margin-right:-0.34em;color:{lcol};margin-top:5px;">VISION</span>
            </div>
            <div style="display:flex;flex-direction:column;align-items:center;margin-top:-2px;">
              <span class="f-wide" style="font-size:46px;line-height:0.9;background:{pgrad};-webkit-background-clip:text;-webkit-text-fill-color:transparent;">{pnum}</span>
              {layer_badge}
            </div>
          </div>
        </div>"""

    # =========================================================================
    # 5. VIDEO CODEC — Broadcast Studio Codec Stamps (Knockout / Sliced / Metallic)
    # =========================================================================
    if bid == "vc-av1":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <span class="f-wide" style="font-size:78px;letter-spacing:0.02em;line-height:0.9;background:linear-gradient(135deg,#FFFFFF 0%,#6EE7B7 55%,#06B6D4 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;">AV1</span>
            <div style="display:flex;flex-direction:column;border-left:3px solid #34D399;padding-left:10px;line-height:1.1;">
              <span class="f-din" style="font-size:22px;font-weight:800;color:#6EE7B7;letter-spacing:0.12em;">OPEN</span>
              <span class="f-din" style="font-size:22px;font-weight:700;color:#CBD5E1;letter-spacing:0.12em;">CODEC</span>
            </div>
          </div>
        </div>"""

    if bid == "vc-hevc":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <span class="f-wide" style="font-size:64px;color:#FFFFFF;letter-spacing:0.03em;line-height:1;">HEVC</span>
            <span class="f-wide" style="background:linear-gradient(135deg,#34D399,#059669);color:#04150E;font-size:34px;padding:7px 14px;border-radius:10px;line-height:1;letter-spacing:0.03em;">H.265</span>
          </div>
        </div>"""

    if bid == "vc-avc":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <span class="f-wide" style="font-size:64px;color:#E2E8F0;letter-spacing:0.03em;line-height:1;">AVC</span>
            <span class="f-wide" style="background:linear-gradient(135deg,#38BDF8,#0284C7);color:#04121D;font-size:34px;padding:7px 14px;border-radius:10px;line-height:1;letter-spacing:0.03em;">H.264</span>
          </div>
        </div>"""

    if bid == "vc-prores":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;flex-direction:column;align-items:flex-start;line-height:0.9;">
            <span class="f-din" style="font-size:20px;font-weight:700;letter-spacing:0.3em;color:#F5C451;">APPLE STUDIO</span>
            <span class="f-gill" style="font-size:64px;font-weight:700;background:linear-gradient(180deg,#FFFFFF 0%,#FDE68A 65%,#D97706 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;letter-spacing:0.02em;margin-top:2px;">ProRes</span>
          </div>
        </div>"""

    if grp == "gvc":
        lbl = html_lib.escape(badge["label"])
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <span class="f-wide" style="font-size:62px;color:#F1F5F9;letter-spacing:0.04em;line-height:1;">{lbl}</span>
            <span class="f-din" style="font-size:20px;font-weight:700;color:{accent};border:2.2px solid {accent};padding:4px 9px;border-radius:7px;letter-spacing:0.12em;line-height:1;">VIDEO</span>
          </div>
        </div>"""

    # =========================================================================
    # 6. BIT DEPTH — Sculpted Color-Gradient Stepped Bars + Huge Numerals
    # =========================================================================
    if grp == "gbd":
        num = badge["label"].split("-")[0]
        bars = [("#38BDF8", 22), ("#34D399", 36), ("#FBBF24", 50), ("#F43F5E", 64)] if num != "8" else [("#64748B", 24), ("#94A3B8", 40), ("#E2E8F0", 56)]
        b_svg = "".join(f'<rect x="{i*12}" y="{68-bh}" width="8" height="{bh}" rx="3" fill="{c}"/>' for i, (c, bh) in enumerate(bars))
        bw = len(bars) * 12
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:12px;">
            <svg width="{bw}" height="68" viewBox="0 0 {bw} 68">{b_svg}</svg>
            <div style="display:flex;align-items:baseline;">
              <span class="f-wide" style="font-size:76px;color:#FFFFFF;line-height:0.9;">{num}</span>
              <span class="f-din" style="font-size:32px;font-weight:800;color:{accent};letter-spacing:0.1em;margin-left:5px;">BIT</span>
            </div>
          </div>
        </div>"""

    # =========================================================================
    # 7. AUDIO CODECS — Official Dolby, TrueHD Knockout, DTS:X, DTS Rings, Hi-Res Gold!
    # =========================================================================
    if bid == "aud-atmos-thd":
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:14px;">
            <div style="display:flex;flex-direction:column;align-items:center;">
              <div style="display:flex;align-items:center;gap:8px;">
                {svg_dolby_dd(44, "#FFFFFF")}
                <span class="f-gill" style="font-size:48px;font-weight:700;color:#FFFFFF;line-height:0.9;">Dolby</span>
              </div>
              <span class="f-din" style="font-size:21px;font-weight:700;letter-spacing:0.32em;margin-right:-0.32em;color:#7DD3FC;margin-top:4px;">ATMOS</span>
            </div>
            <div style="display:inline-flex;align-items:center;line-height:1;">
              <span class="f-wide" style="font-size:44px;color:#38BDF8;letter-spacing:0.01em;">TRUE</span>
              <span class="f-wide" style="background:#38BDF8;color:#06121E;font-size:44px;padding:4px 10px;border-radius:6px;margin-left:3px;">HD</span>
            </div>
          </div>
        </div>"""

    if bid == "aud-atmos-ddp":
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:14px;">
            <div style="display:flex;flex-direction:column;align-items:center;">
              <div style="display:flex;align-items:center;gap:8px;">
                {svg_dolby_dd(44, "#FFFFFF")}
                <span class="f-gill" style="font-size:48px;font-weight:700;color:#FFFFFF;line-height:0.9;">Dolby</span>
              </div>
              <span class="f-din" style="font-size:21px;font-weight:700;letter-spacing:0.32em;margin-right:-0.32em;color:#A5B4FC;margin-top:4px;">ATMOS</span>
            </div>
            <span class="f-wide" style="background:linear-gradient(135deg,#818CF8,#4F46E5);color:#FFFFFF;font-size:40px;padding:6px 14px;border-radius:9px;line-height:1;">DD+</span>
          </div>
        </div>"""

    if bid == "aud-atmos":
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;flex-direction:column;align-items:center;">
            <div style="display:flex;align-items:center;gap:10px;">
              {svg_dolby_dd(50, "#FFFFFF")}
              <span class="f-gill" style="font-size:58px;font-weight:700;color:#FFFFFF;line-height:0.88;">Dolby</span>
            </div>
            <span class="f-din" style="font-size:24px;font-weight:700;letter-spacing:0.4em;margin-right:-0.4em;color:#7DD3FC;margin-top:6px;">ATMOS</span>
          </div>
        </div>"""

    if bid == "aud-truehd":
        # Authentic iconic cyan TRUE + inverted block HD!
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;line-height:1;">
            <span class="f-wide" style="font-size:66px;color:#1CB5F0;letter-spacing:0.01em;">TRUE</span>
            <span class="f-wide" style="background:linear-gradient(180deg,#38BDF8,#0284C7);color:#06121E;font-size:66px;padding:5px 14px;border-radius:8px;margin-left:5px;">HD</span>
          </div>
        </div>"""

    if bid == "aud-ddp":
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;flex-direction:column;align-items:center;">
            <div style="display:flex;align-items:center;gap:10px;">
              {svg_dolby_dd(48, "#FFFFFF")}
              <span class="f-gill" style="font-size:56px;font-weight:700;color:#FFFFFF;line-height:0.88;">Dolby</span>
            </div>
            <span class="f-din" style="font-size:21px;font-weight:700;letter-spacing:0.22em;margin-right:-0.22em;color:#A5B4FC;margin-top:6px;">DIGITAL PLUS</span>
          </div>
        </div>"""

    if bid == "aud-dd":
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;flex-direction:column;align-items:center;">
            <div style="display:flex;align-items:center;gap:10px;">
              {svg_dolby_dd(48, "#FFFFFF")}
              <span class="f-gill" style="font-size:56px;font-weight:700;color:#FFFFFF;line-height:0.88;">Dolby</span>
            </div>
            <span class="f-din" style="font-size:22px;font-weight:700;letter-spacing:0.32em;margin-right:-0.32em;color:#CBD5E1;margin-top:6px;">DIGITAL</span>
          </div>
        </div>"""

    if bid == "aud-dtsx":
        # Authentic chunky lowercase 'dts' + massive diagonal golden-amber 'X'!
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <span class="f-wide" style="font-size:74px;color:#FFFFFF;letter-spacing:-0.04em;line-height:0.85;">dts</span>
            <svg width="68" height="72" viewBox="0 0 68 72" fill="none">
              <defs><linearGradient id="dxg" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#FFE066"/><stop offset="50%" stop-color="#FF9F1C"/><stop offset="100%" stop-color="#EA580C"/></linearGradient></defs>
              <path d="M8 6L24 6L60 66H44L8 6Z" fill="url(#dxg)"/>
              <path d="M58 6L43 6L8 66H23L58 6Z" fill="url(#dxg)" opacity="0.92"/>
            </svg>
          </div>
        </div>"""

    if bid in ("aud-dtshd-ma", "aud-dtshd-hra", "aud-dtshd", "aud-dts-es", "aud-dts"):
        sub_map = {
            "aud-dtshd-ma":  ("dts-HD", "Master Audio"),
            "aud-dtshd-hra": ("dts-HD", "High Resolution"),
            "aud-dtshd":     ("dts-HD", ""),
            "aud-dts-es":    ("dts-ES", ""),
            "aud-dts":       ("dts",    ""),
        }
        main_t, sub_t = sub_map[bid]
        sub_html = f'<span class="f-gill" style="font-size:24px;font-weight:600;letter-spacing:0.06em;color:#FED7AA;margin-top:3px;line-height:1;">{sub_t}</span>' if sub_t else ""
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:12px;">
            {svg_dts_rings(58)}
            <div style="display:flex;flex-direction:column;align-items:flex-start;">
              <span class="f-wide" style="font-size:58px;color:#FFFFFF;letter-spacing:-0.02em;line-height:0.88;">{main_t}</span>
              {sub_html}
            </div>
          </div>
        </div>"""

    if bid == "aud-vivid":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:12px;">
            <svg width="56" height="62" viewBox="0 0 56 62" fill="none">
              <rect x="2" y="22" width="7" height="18" rx="3.5" fill="#F472B6"/>
              <rect x="13" y="12" width="7" height="38" rx="3.5" fill="#C084FC"/>
              <rect x="24" y="4" width="7" height="54" rx="3.5" fill="#818CF8"/>
              <rect x="35" y="12" width="7" height="38" rx="3.5" fill="#38BDF8"/>
              <rect x="46" y="22" width="7" height="18" rx="3.5" fill="#34D399"/>
            </svg>
            <div style="display:flex;flex-direction:column;line-height:0.92;">
              <span class="f-gill" style="font-size:48px;font-weight:700;background:linear-gradient(90deg,#FFFFFF,#F472B6,#C084FC);-webkit-background-clip:text;-webkit-text-fill-color:transparent;">Audio Vivid</span>
              <span class="f-cjk" style="font-size:20px;font-weight:700;letter-spacing:0.24em;color:#FBCFE8;margin-top:4px;">菁彩声</span>
            </div>
          </div>
        </div>"""

    if bid in ("aud-flac", "aud-lpcm"):
        # Iconic Sony-style Black & Gold Hi-Res Audio double-tier plaque!
        lbl = "FLAC" if bid == "aud-flac" else "LPCM"
        sub = "LOSSLESS" if bid == "aud-flac" else "UNCOMPRESSED"
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:12px;">
            <div style="display:flex;flex-direction:column;border:2.5px solid #F5C451;border-radius:8px;overflow:hidden;line-height:1;">
              <span class="f-wide" style="background:#0B0E16;color:#F5C451;font-size:18px;padding:4px 9px;letter-spacing:0.06em;text-align:center;">Hi-Res</span>
              <span class="f-wide" style="background:linear-gradient(135deg,#FDE68A,#D97706);color:#090C12;font-size:17px;padding:4px 9px;letter-spacing:0.08em;text-align:center;">AUDIO</span>
            </div>
            <div style="display:flex;flex-direction:column;line-height:0.9;">
              <span class="f-wide" style="font-size:58px;background:linear-gradient(180deg,#FFFBEB,#F5C451);-webkit-background-clip:text;-webkit-text-fill-color:transparent;letter-spacing:0.04em;">{lbl}</span>
              <span class="f-din" style="font-size:16px;font-weight:700;letter-spacing:0.2em;color:#FDE68A;margin-top:4px;">{sub}</span>
            </div>
          </div>
        </div>"""

    if bid in ("aud-opus", "aud-aac", "aud-mp3"):
        lbl = badge["label"]
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:8px;">
            <span class="f-wide" style="font-size:66px;color:#F8FAFC;letter-spacing:0.04em;line-height:0.9;">{lbl}</span>
            <span style="width:12px;height:12px;border-radius:50%;background:{accent};align-self:flex-end;margin-bottom:10px;"></span>
          </div>
        </div>"""

    # =========================================================================
    # 8. AUDIO CHANNELS — Sculptural Surround Acoustic Dome cradling the numbers!
    # =========================================================================
    if grp == "gc":
        hdots = 3 if bid in ("ch-714", "ch-512") else 0
        col = "#F5C451" if bid in ("ch-714", "ch-71") else ("#38BDF8" if bid in ("ch-512", "ch-51", "ch-61") else "#94A3B8")
        return f'<div class="wrap" id="badge">{svg_surround_dome(badge["label"], col, hdots)}</div>'

    # =========================================================================
    # 9. FRAME RATE — Ultra-Wide Sculpted Racing-Cinema Numerals + Superscript FPS!
    # =========================================================================
    if grp == "gfps":
        num = badge["label"]
        is_hi = num in ("120", "60", "50")
        gtxt = "linear-gradient(180deg,#FFFFFF 0%,#BAE6FD 65%,#38BDF8 100%)" if is_hi else "linear-gradient(180deg,#FFFFFF 0%,#CBD5E1 100%)"
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:flex-start;line-height:0.84;">
            <span class="f-wide" style="font-size:84px;font-style:italic;letter-spacing:-0.03em;background:{gtxt};-webkit-background-clip:text;-webkit-text-fill-color:transparent;padding-right:4px;">{num}</span>
            <span class="f-wide" style="font-size:25px;color:{accent};letter-spacing:0.04em;margin-top:8px;">FPS</span>
          </div>
        </div>"""

    # =========================================================================
    # 10. EDITION & IMAX — True Theatrical Wordmarks (IMAX, Open Matte, Criterion...)
    # =========================================================================
    if bid == "ed-imax-e":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;flex-direction:column;align-items:center;line-height:0.85;">
            <span class="f-wide" style="font-size:66px;letter-spacing:0.14em;margin-right:-0.14em;color:#FFFFFF;">IMAX</span>
            <span class="f-din" style="font-size:27px;font-weight:400;letter-spacing:0.24em;margin-right:-0.24em;color:#CBD5E1;margin-top:6px;">ENHANCED</span>
          </div>
        </div>"""

    if bid == "ed-imax":
        return """<div class="wrap" id="badge">
          <span class="f-wide" style="font-size:74px;letter-spacing:0.16em;margin-right:-0.16em;background:linear-gradient(180deg,#FFFFFF 0%,#DBEAFE 65%,#60A5FA 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;line-height:1;">IMAX</span>
        </div>"""

    if bid == "ed-openmatte":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <svg width="24" height="78" viewBox="0 0 24 78" fill="none">
              <path d="M22 4H6V74H22" stroke="#38BDF8" stroke-width="5.5" stroke-linecap="square"/>
            </svg>
            <div style="display:flex;flex-direction:column;align-items:center;line-height:0.9;">
              <span class="f-wide" style="font-size:38px;color:#FFFFFF;letter-spacing:0.1em;">OPEN</span>
              <span class="f-din" style="font-size:30px;font-weight:700;color:#7DD3FC;letter-spacing:0.16em;margin-top:3px;">MATTE</span>
            </div>
            <svg width="24" height="78" viewBox="0 0 24 78" fill="none">
              <path d="M2 4H18V74H2" stroke="#38BDF8" stroke-width="5.5" stroke-linecap="square"/>
            </svg>
          </div>
        </div>"""

    if bid == "ed-criterion":
        # Iconic art-house Criterion bold broken 'C' emblem!
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:12px;">
            <svg width="64" height="64" viewBox="0 0 64 64" fill="none">
              <path d="M51 19A24 24 0 1 0 51 45" stroke="#F5C451" stroke-width="9" stroke-linecap="butt"/>
            </svg>
            <div style="display:flex;flex-direction:column;line-height:0.95;">
              <span class="f-serif" style="font-size:44px;font-weight:700;letter-spacing:0.08em;color:#FFFFFF;">CRITERION</span>
              <span class="f-din" style="font-size:17px;font-weight:600;letter-spacing:0.32em;color:#F5C451;margin-top:4px;">COLLECTION</span>
            </div>
          </div>
        </div>"""

    if grp == "ged":
        lbl = html_lib.escape(badge["label"])
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;flex-direction:column;align-items:center;">
            <span class="f-serif" style="font-size:44px;font-weight:700;letter-spacing:0.08em;background:linear-gradient(180deg,#FFFBEB,#F5C451);-webkit-background-clip:text;-webkit-text-fill-color:transparent;line-height:1;">{lbl}</span>
            <div style="display:flex;align-items:center;gap:8px;margin-top:6px;width:100%;">
              <span style="flex:1;height:2px;background:linear-gradient(90deg,transparent,{accent});"></span>
              <span style="color:{accent};font-size:14px;">✦</span>
              <span style="flex:1;height:2px;background:linear-gradient(90deg,{accent},transparent);"></span>
            </div>
          </div>
        </div>"""

    # =========================================================================
    # 11. STREAMING PLATFORMS — Authentic Brand Wordmarks (Zero generic boxes!)
    # =========================================================================
    if bid == "sp-netflix":
        return """<div class="wrap" id="badge">
          <span class="f-imp" style="font-size:78px;letter-spacing:0.06em;background:linear-gradient(180deg,#FF1E27 0%,#E50914 60%,#990007 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;line-height:0.92;">NETFLIX</span>
        </div>"""

    if bid == "sp-apple":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:8px;">
            <svg width="42" height="52" viewBox="0 0 42 52" fill="#FFFFFF">
              <path d="M29.4 27.6C29.4 21.8 34.2 18.9 34.4 18.8C31.7 14.8 27.5 14.3 26.0 14.2C22.4 13.8 18.9 16.3 17.1 16.3C15.2 16.3 12.4 14.2 9.4 14.3C5.5 14.4 1.9 16.6 0 20.1C-4.1 27.2 -1.0 37.7 2.9 43.4C4.8 46.2 7.1 49.3 10.1 49.2C13.0 49.1 14.1 47.3 17.6 47.3C21.1 47.3 22.1 49.2 25.2 49.1C28.3 49.1 30.3 46.3 32.2 43.5C34.4 40.3 35.3 37.2 35.4 37.0C35.3 36.9 29.5 34.7 29.4 27.6Z" transform="translate(3,0)"/>
              <path d="M24.2 10.3C25.8 8.3 26.9 5.6 26.6 2.8C24.2 2.9 21.3 4.4 19.6 6.4C18.1 8.1 16.8 10.9 17.2 13.6C19.8 13.8 22.5 12.3 24.2 10.3Z" transform="translate(3,0)"/>
            </svg>
            <span class="f-gill" style="font-size:68px;font-weight:700;color:#FFFFFF;letter-spacing:-0.02em;line-height:0.9;">tv+</span>
          </div>
        </div>"""

    if bid == "sp-disney":
        return """<div class="wrap" id="badge">
          <div style="position:relative;display:inline-flex;flex-direction:column;align-items:center;">
            <svg width="168" height="32" viewBox="0 0 168 32" fill="none" style="margin-bottom:-10px;">
              <defs><linearGradient id="dsg" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="#38BDF8" stop-opacity="0"/><stop offset="55%" stop-color="#38BDF8"/><stop offset="100%" stop-color="#FFFFFF"/></linearGradient></defs>
              <path d="M12 28C48 2 118 2 152 24" stroke="url(#dsg)" stroke-width="4" stroke-linecap="round"/>
            </svg>
            <div style="display:flex;align-items:baseline;">
              <span class="f-serif" style="font-size:58px;font-weight:700;font-style:italic;color:#FFFFFF;letter-spacing:0.01em;line-height:0.95;">Disney</span>
              <span class="f-wide" style="font-size:56px;color:#38BDF8;margin-left:3px;line-height:0.9;">+</span>
            </div>
          </div>
        </div>"""

    if bid == "sp-max":
        return """<div class="wrap" id="badge">
          <span class="f-wide" style="font-size:78px;background:linear-gradient(135deg,#FFFFFF 0%,#A5B4FC 55%,#4F46E5 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;letter-spacing:-0.03em;line-height:0.9;">max</span>
        </div>"""

    if bid == "sp-prime":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;flex-direction:column;align-items:center;">
            <span class="f-gill" style="font-size:58px;font-weight:700;color:#FFFFFF;letter-spacing:0.01em;line-height:0.86;">prime</span>
            <svg width="136" height="24" viewBox="0 0 136 24" fill="none" style="margin-top:2px;">
              <path d="M12 6C44 22 92 22 122 8" stroke="#00A8E1" stroke-width="5.5" stroke-linecap="round"/>
              <path d="M111 4L126 7L119 20" stroke="#00A8E1" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
            </svg>
          </div>
        </div>"""

    if bid == "sp-hulu":
        return """<div class="wrap" id="badge">
          <span class="f-wide" style="font-size:78px;color:#1CE783;letter-spacing:-0.02em;line-height:0.9;">hulu</span>
        </div>"""

    if bid == "sp-paramount":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:8px;">
            <svg width="56" height="54" viewBox="0 0 56 54" fill="none">
              <path d="M8 46L28 12L48 46H8Z" fill="url(#sg-blue-bd)"/>
              <path d="M19 27L28 12L37 27L31 24L28 28L25 24L19 27Z" fill="#FFFFFF"/>
              <path d="M6 26C10 8 46 8 50 26" stroke="#60A5FA" stroke-width="3" stroke-dasharray="3 6" stroke-linecap="round"/>
            </svg>
            <span class="f-gill" style="font-size:50px;font-weight:700;font-style:italic;color:#FFFFFF;line-height:0.95;">Paramount<span style="color:#38BDF8;font-style:normal;">+</span></span>
          </div>
        </div>"""

    if bid == "sp-peacock":
        dots = "".join(
            f'<circle cx="{12 if i%2==0 else 26}" cy="{10 + (i//2)*16}" r="6" fill="{c}"/>'
            for i, c in enumerate(["#FACC15", "#FB923C", "#F43F5E", "#A855F7", "#38BDF8", "#34D399"])
        )
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <span class="f-gill" style="font-size:62px;font-weight:700;color:#FFFFFF;letter-spacing:-0.01em;line-height:0.9;">peacock</span>
            <svg width="36" height="54" viewBox="0 0 36 54">{dots}</svg>
          </div>
        </div>"""

    if bid == "sp-crunchy":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <svg width="52" height="52" viewBox="0 0 52 52" fill="none">
              <circle cx="26" cy="26" r="22" fill="#F97316"/>
              <circle cx="30" cy="26" r="14" fill="#0A0D16"/>
              <circle cx="35" cy="26" r="8" fill="#F97316"/>
            </svg>
            <span class="f-gill" style="font-size:48px;font-weight:700;color:#FB923C;letter-spacing:0.01em;line-height:0.95;">crunchyroll</span>
          </div>
        </div>"""

    if bid == "sp-bilibili":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <svg width="56" height="56" viewBox="0 0 56 56" fill="none">
              <path d="M16 6L23 15M40 6L33 15" stroke="#FB7299" stroke-width="4.5" stroke-linecap="round"/>
              <rect x="5" y="15" width="46" height="34" rx="10" stroke="#FB7299" stroke-width="4.5" fill="rgba(251,114,153,0.12)"/>
              <line x1="19" y1="27" x2="19" y2="36" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round"/>
              <line x1="37" y1="27" x2="37" y2="36" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round"/>
            </svg>
            <span class="f-gill" style="font-size:56px;font-weight:700;color:#FB7299;letter-spacing:0.01em;line-height:0.95;">bilibili</span>
          </div>
        </div>"""

    # =========================================================================
    # 12. AUDIO LANGUAGE — Editorial Cinema Seal / Poster Typography!
    # =========================================================================
    if bid in ("lang-mc", "lang-zh", "lang-yue"):
        cfg = {
            "lang-mc":  ("国粤", "双语", "#F5C451", "#FB7185"),
            "lang-zh":  ("国语", "配音", "#FB7185", "#E11D48"),
            "lang-yue": ("粤语", "原声", "#FBBF24", "#D97706"),
        }
        t1, t2, c1, c2 = cfg[bid]
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:8px;">
            <span class="f-cjk-serif" style="background:linear-gradient(145deg,{c1},{c2});color:#0A0C12;font-size:46px;font-weight:900;padding:8px 14px;border-radius:10px;line-height:1;letter-spacing:0.04em;">{t1}</span>
            <span class="f-cjk" style="font-size:36px;font-weight:800;color:#F8FAFC;letter-spacing:0.08em;line-height:1;">{t2}</span>
          </div>
        </div>"""

    if grp == "gla":
        lbl = badge["label"]
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:8px;">
            <span style="width:8px;height:52px;border-radius:4px;background:linear-gradient(180deg,{accent},{accent2});"></span>
            <span class="f-wide" style="font-size:56px;color:#F8FAFC;letter-spacing:0.06em;line-height:0.95;">{lbl}</span>
          </div>
        </div>"""

    # =========================================================================
    # 13. SUBTITLES — Luminous Cinema Caption Art!
    # =========================================================================
    if bid == "sub-ass":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <span class="f-cjk" style="font-size:50px;font-weight:900;background:linear-gradient(90deg,#FFF5B8 0%,#F5C451 50%,#F472B6 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;line-height:1;letter-spacing:0.04em;">特效字幕</span>
            <span class="f-wide" style="font-size:24px;border:2.5px solid #F5C451;color:#FDE68A;padding:4px 9px;border-radius:7px;line-height:1;">ASS</span>
          </div>
        </div>"""

    if bid == "sub-bilingual":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:8px;">
            <span class="f-cjk" style="font-size:50px;font-weight:900;background:linear-gradient(90deg,#6EE7B7,#38BDF8);-webkit-background-clip:text;-webkit-text-fill-color:transparent;line-height:1;letter-spacing:0.04em;">双语</span>
            <span class="f-cjk" style="font-size:44px;font-weight:700;color:#F8FAFC;line-height:1;letter-spacing:0.04em;">字幕</span>
          </div>
        </div>"""

    # sub-zh
    return """<div class="wrap" id="badge">
      <div style="display:inline-flex;align-items:center;gap:10px;">
        <span class="f-wide" style="background:#FB7185;color:#0B0D14;font-size:28px;padding:6px 10px;border-radius:7px;line-height:1;">CC</span>
        <span class="f-cjk" style="font-size:48px;font-weight:900;color:#FFFFFF;line-height:1;letter-spacing:0.05em;">中文字幕</span>
      </div>
    </div>"""


def tight_normalize_png(png_path: Path, target_h: int = TARGET_H, pad_y: int = 4, pad_x: int = 6) -> int:
    """
    Trims all excess transparent margins around the rendered logo and scales it
    so the artwork fills ~94% of target_h (matching full-bleed cinema brand logos
    like Epx-Badge, never tiny/cramped at 22-26dp in-app height!).
    """
    im = Image.open(png_path).convert("RGBA")
    # Use alpha threshold > 14 so faint drop-shadow tails don't shrink the logo!
    alpha = im.split()[3]
    mask = alpha.point(lambda a: 255 if a > 18 else 0)
    bbox = mask.getbbox()
    if not bbox:
        return im.width
    # Expand bbox slightly by 2px to preserve soft anti-aliased edges
    x0 = max(0, bbox[0] - 2)
    y0 = max(0, bbox[1] - 2)
    x1 = min(im.width, bbox[2] + 2)
    y1 = min(im.height, bbox[3] + 2)
    cropped = im.crop((x0, y0, x1, y1))

    inner_h = target_h - pad_y * 2
    scale = inner_h / cropped.height
    # Cap horizontal width scaling for very flat single-line wordmarks so they don't blow up too huge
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


def render_signature_pack():
    png_dir = ROOT / "assets" / "png" / "signature-art"
    png_dir.mkdir(parents=True, exist_ok=True)

    widths = {}
    with sync_playwright() as p:
        exe_candidates = [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        ]
        exe = next((x for x in exe_candidates if os.path.exists(x)), None)
        browser = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
        page = browser.new_page(viewport={"width": 1600, "height": CANVAS_H}, device_scale_factor=2)
        page.set_content(f"<!doctype html><html><head><meta charset='utf-8'><style>{BASE_CSS}</style></head><body>{SHARED_DEFS}<div id='mount'></div></body></html>")

        for b in BADGES:
            snippet = render_signature_html(b)
            page.evaluate("(html) => { document.getElementById('mount').innerHTML = html; }", snippet)
            el = page.locator("#badge")
            out_path = png_dir / f"{b['id']}.png"
            el.screenshot(path=str(out_path), omit_background=True)
            widths[b["id"]] = tight_normalize_png(out_path)

        browser.close()

    dim_path = ROOT / "assets" / "dimensions.json"
    dims = json.loads(dim_path.read_text(encoding="utf-8")) if dim_path.exists() else {}
    dims["signature-art"] = widths
    dim_path.write_text(json.dumps(dims, indent=2), encoding="utf-8")
    print(f"Done signature-art: {len(BADGES)} full-bleed 128px sculptural PNG badges!")


if __name__ == "__main__":
    render_signature_pack()
