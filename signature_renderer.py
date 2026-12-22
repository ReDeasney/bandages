"""
CineBadges Grand Slam — Style 5: Signature Art (200 枚影院艺术品牌标)
Zero-template, family-by-family individually art-directed sculptural cinema logos!
Every single badge is rendered at 2x scale, pixel-tight cropped, and normalized to
128px height (~94% full-bleed vertical fill) so it stays bold, spacious, and razor-sharp
at 22-26dp in-app display height.
"""

import os
import json
import html as html_lib
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
from catalog import BADGES

ROOT = Path(__file__).resolve().parent
CANVAS_H = 180
TARGET_H = 128

SHARED_DEFS = """
<svg width="0" height="0" style="position:absolute;width:0;height:0;overflow:hidden">
  <defs>
    <linearGradient id="sg-blue-bd" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#38BDF8"/>
      <stop offset="55%" stop-color="#0284C7"/>
      <stop offset="100%" stop-color="#1D4ED8"/>
    </linearGradient>
    <linearGradient id="sg-gold" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FFF7D1"/>
      <stop offset="50%" stop-color="#F6C851"/>
      <stop offset="100%" stop-color="#C88212"/>
    </linearGradient>
    <linearGradient id="sg-prism" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FF4D6D"/>
      <stop offset="33%" stop-color="#FFB703"/>
      <stop offset="66%" stop-color="#2EC4B6"/>
      <stop offset="100%" stop-color="#8B5CF6"/>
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


def svg_dolby_dd(h=54, fill="#FFFFFF"):
    w = int(round(h * 1.38))
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 76 54" fill="none" xmlns="http://www.w3.org/2000/svg">
      <path d="M2 3H17C30.5 3 36.5 13 36.5 27C36.5 41 30.5 51 17 51H2V3Z" fill="{fill}"/>
      <path d="M74 3H59C45.5 3 39.5 13 39.5 27C39.5 41 45.5 51 59 51H74V3Z" fill="{fill}"/>
    </svg>"""


def svg_dts_rings(h=54):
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
    w = int(round(h * 1.35))
    bars = [
        (4, 20, 9, 34, "#D9264E"), (13, 15, 9, 44, "#F45B2A"),
        (22, 11, 9, 52, "#F7981D"), (31, 8, 9, 58, "#FCD12A"),
        (40, 5, 9, 64, "#7ED957"), (49, 8, 9, 58, "#1EC8B8"),
        (58, 12, 9, 50, "#2B8CFF"), (67, 17, 9, 40, "#8E5BFF"),
    ]
    rects = "".join(
        f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="3.2" fill="{c}" opacity="0.94"/>'
        for x, y, bw, bh, c in bars
    )
    return f'<svg width="{w}" height="{h}" viewBox="0 0 82 74" xmlns="http://www.w3.org/2000/svg">{rects}</svg>'


def svg_hdr_star(h=62):
    petals = [(0, "#FF4D6D"), (60, "#FF9F1C"), (120, "#FFE066"), (180, "#2EC4B6"), (240, "#3A86FF"), (300, "#B5179E")]
    g = "".join(
        f'<ellipse cx="36" cy="16" rx="8.5" ry="17" fill="{c}" opacity="0.92" transform="rotate({deg} 36 36)"/>'
        for deg, c in petals
    )
    return f'<svg width="{h}" height="{h}" viewBox="0 0 72 72" xmlns="http://www.w3.org/2000/svg">{g}<circle cx="36" cy="36" r="7" fill="#FFFFFF" opacity="0.88"/></svg>'


def svg_bluray_swoosh(h=52):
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
    dots = ""
    if height_dots == 4:
        dots = (
            f'<circle cx="34" cy="18" r="5" fill="{accent}"/>'
            f'<circle cx="58" cy="8" r="4.8" fill="#FFFFFF"/>'
            f'<circle cx="82" cy="8" r="4.8" fill="#FFFFFF"/>'
            f'<circle cx="106" cy="18" r="5" fill="{accent}"/>'
        )
    elif height_dots > 0:
        dots = (
            f'<circle cx="44" cy="14" r="5" fill="{accent}"/>'
            f'<circle cx="96" cy="14" r="5" fill="{accent}"/>'
            f'<circle cx="70" cy="7" r="4" fill="#FFFFFF" opacity="0.9"/>'
        )
    fs = 34 if len(ch_text) > 3 else 42
    return f"""
    <svg width="146" height="106" viewBox="0 0 140 102" fill="none" xmlns="http://www.w3.org/2000/svg">
      {dots}
      <path d="M22 76C22 44 43 22 70 22C97 22 118 44 118 76" stroke="#FFFFFF" stroke-width="6.5" stroke-linecap="round"/>
      <path d="M32 75C32 51 49 34 70 34C91 34 108 51 108 75" stroke="{accent}" stroke-width="3.2" stroke-linecap="round" opacity="0.82"/>
      <rect x="8" y="60" width="12" height="30" rx="6" fill="{accent}"/>
      <rect x="23" y="54" width="9" height="38" rx="4.5" fill="#FFFFFF"/>
      <rect x="120" y="60" width="12" height="30" rx="6" fill="{accent}"/>
      <rect x="108" y="54" width="9" height="38" rx="4.5" fill="#FFFFFF"/>
      <text x="70" y="83" text-anchor="middle" fill="#FFFFFF" font-family="Bahnschrift, Arial Black, sans-serif" font-size="{fs}" font-weight="800" letter-spacing="0.5">{ch_text}</text>
    </svg>
    """


def render_signature_html(badge: dict) -> str:
    bid = badge["id"]
    grp = badge["group"]
    accent = badge["accent"]
    accent2 = badge["accent2"]

    # =========================================================================
    # 1. RESOLUTION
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

    if grp == "gr":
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
    # 2. SOURCE & RELEASE
    # =========================================================================
    if bid == "src-uhd-remux":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;flex-direction:column;align-items:center;">
            <div style="display:flex;align-items:center;border-radius:10px;overflow:hidden;border:2.5px solid #38BDF8;">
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

    if bid == "src-dvd-remux":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <span class="f-wide" style="font-size:52px;font-style:italic;color:#CBD5E1;line-height:1;">DVD</span>
            <span class="f-wide" style="background:linear-gradient(135deg,#E2E8F0,#60A5FA);color:#090D16;font-size:40px;padding:5px 14px;border-radius:9px;line-height:1;letter-spacing:0.05em;">REMUX</span>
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

    if bid in ("src-web-dl", "src-webrip", "src-web"):
        tag = {"src-web-dl": "DL", "src-webrip": "RIP", "src-web": "STREAM"}[bid]
        c_top = {"src-web-dl": "#2DD4BF", "src-webrip": "#38BDF8", "src-web": "#67E8F9"}[bid]
        c_bot = {"src-web-dl": "#0D9488", "src-webrip": "#0284C7", "src-web": "#0891B2"}[bid]
        tfs = "38px" if tag == "STREAM" else "52px"
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:8px;">
            <svg width="46" height="58" viewBox="0 0 46 58" fill="none">
              <path d="M12 18C20 10 34 10 42 18" stroke="{c_top}" stroke-width="4.5" stroke-linecap="round"/>
              <path d="M17 28C22 23 32 23 37 28" stroke="{c_top}" stroke-width="4.5" stroke-linecap="round" opacity="0.82"/>
              <circle cx="27" cy="40" r="6" fill="#FFFFFF"/>
            </svg>
            <span class="f-wide" style="font-size:62px;color:#FFFFFF;letter-spacing:0.02em;line-height:1;">WEB</span>
            <span class="f-wide" style="background:linear-gradient(135deg,{c_top},{c_bot});color:#041517;font-size:{tfs};padding:6px 15px;border-radius:12px;line-height:1;letter-spacing:0.03em;">{tag}</span>
          </div>
        </div>"""

    if bid in ("src-uhdtv", "src-hdtv"):
        is_uhd = bid == "src-uhdtv"
        box_txt = "UHD" if is_uhd else "HD"
        grad = "linear-gradient(135deg,#6EE7B7 0%,#22D3EE 55%,#0284C7 100%)" if is_uhd else "linear-gradient(135deg,#D9F99D 0%,#84CC16 55%,#16A34A 100%)"
        sub_c = "#67E8F9" if is_uhd else "#A3E635"
        sub_t = "4K BROADCAST" if is_uhd else "BROADCAST"
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <div style="background:{grad};padding:8px 18px;border-radius:12px;transform:skewX(-10deg);box-shadow:inset 0 2px 0 rgba(255,255,255,0.5);">
              <span class="f-wide" style="display:inline-block;transform:skewX(10deg);font-size:50px;color:#081612;line-height:1;letter-spacing:0.02em;">{box_txt}</span>
            </div>
            <div style="display:flex;flex-direction:column;line-height:0.9;">
              <span class="f-wide" style="font-size:56px;color:#FFFFFF;letter-spacing:0.04em;">TV</span>
              <span class="f-din" style="font-size:17px;font-weight:700;letter-spacing:0.2em;color:{sub_c};margin-top:3px;">{sub_t}</span>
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

    if bid == "src-laserdisc":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:12px;">
            <svg width="64" height="64" viewBox="0 0 64 64" fill="none">
              <circle cx="32" cy="32" r="28" stroke="url(#sg-prism)" stroke-width="5"/>
              <circle cx="32" cy="32" r="18" stroke="#F5C451" stroke-width="2" opacity="0.6"/>
              <circle cx="32" cy="32" r="8" fill="#F5C451"/>
            </svg>
            <div style="display:flex;flex-direction:column;line-height:0.9;">
              <span class="f-gill" style="font-size:48px;font-weight:700;font-style:italic;background:linear-gradient(90deg,#FFF5B8,#F5C451,#C084FC);-webkit-background-clip:text;-webkit-text-fill-color:transparent;">LaserDisc</span>
              <span class="f-din" style="font-size:17px;font-weight:700;letter-spacing:0.3em;color:#CBD5E1;margin-top:4px;">ANALOG ARCHIVE</span>
            </div>
          </div>
        </div>"""

    if bid == "src-vhs":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;flex-direction:column;align-items:center;">
            <div style="display:flex;align-items:center;gap:10px;">
              <div style="display:flex;flex-direction:column;gap:4px;">
                <span style="width:26px;height:7px;background:#EF4444;border-radius:2px;"></span>
                <span style="width:26px;height:7px;background:#F97316;border-radius:2px;"></span>
                <span style="width:26px;height:7px;background:#FACC15;border-radius:2px;"></span>
              </div>
              <span class="f-wide" style="font-size:66px;color:#FFFFFF;letter-spacing:0.08em;line-height:0.9;">VHS</span>
            </div>
          </div>
        </div>"""

    if bid in ("src-hc", "src-scr", "src-tc", "src-ts", "src-cam"):
        wmap = {
            "src-hc":  ("HC SUB", "BURN-IN", "#F59E0B"),
            "src-scr": ("SCR", "SCREENER", "#FB7185"),
            "src-tc":  ("TC", "TELECINE", "#FB7185"),
            "src-ts":  ("TS", "TELESYNC", "#FB7185"),
            "src-cam": ("CAM", "HDCAM", "#F43F5E"),
        }
        w1, w2, wc = wmap[bid]
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:12px;border:3px solid {wc};border-radius:12px;padding:7px 16px;background:rgba(190,18,60,0.22);">
            <svg width="38" height="38" viewBox="0 0 40 40" fill="none">
              <path d="M20 4L37 35H3L20 4Z" stroke="{wc}" stroke-width="3.5" stroke-linejoin="round" fill="rgba(251,113,133,0.18)"/>
              <rect x="18" y="15" width="4" height="10" rx="2" fill="#FFE4E6"/>
              <circle cx="20" cy="30" r="2.4" fill="#FFE4E6"/>
            </svg>
            <div style="display:flex;flex-direction:column;line-height:0.92;">
              <span class="f-wide" style="font-size:44px;color:#FFE4E6;letter-spacing:0.05em;">{w1}</span>
              <span class="f-din" style="font-size:16px;font-weight:700;letter-spacing:0.2em;color:{wc};margin-top:3px;">{w2}</span>
            </div>
          </div>
        </div>"""

    # =========================================================================
    # 3. BLU-RAY DISC CAPACITY (BD100 / BD66 / BD50 / BD25)
    # =========================================================================
    if grp == "gdisc":
        dcfg = {
            "disc-bd100": ("100", "TRIPLE LAYER", "#F5C451", "#38BDF8"),
            "disc-bd66":  ("66",  "DUAL LAYER UHD", "#38BDF8", "#6366F1"),
            "disc-bd50":  ("50",  "DUAL LAYER", "#60A5FA", "#2563EB"),
            "disc-bd25":  ("25",  "SINGLE LAYER", "#CBD5E1", "#64748B"),
        }
        cap, dsub, c1, c2 = dcfg[bid]
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:12px;">
            <svg width="62" height="62" viewBox="0 0 64 64" fill="none">
              <circle cx="32" cy="32" r="28" stroke="{c1}" stroke-width="4.5" fill="rgba(56,189,248,0.1)"/>
              <circle cx="32" cy="32" r="10" stroke="{c2}" stroke-width="3.5"/>
              <path d="M44 16L38 24M20 48L26 40" stroke="#FFFFFF" stroke-width="3.5" stroke-linecap="round"/>
            </svg>
            <div style="display:flex;flex-direction:column;line-height:0.88;">
              <div style="display:flex;align-items:baseline;">
                <span class="f-wide" style="font-size:56px;color:#FFFFFF;letter-spacing:0.02em;">BD</span>
                <span class="f-wide" style="font-size:58px;background:linear-gradient(180deg,#FFFFFF,{c1});-webkit-background-clip:text;-webkit-text-fill-color:transparent;margin-left:3px;">{cap}</span>
              </div>
              <span class="f-din" style="font-size:16px;font-weight:700;letter-spacing:0.18em;color:{c1};margin-top:4px;">{dsub}</span>
            </div>
          </div>
        </div>"""

    # =========================================================================
    # 4. DYNAMIC RANGE & 3D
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

    if bid in ("vis-hdr10p-adapt", "vis-hdr10p"):
        sub_ad = '<span class="f-din" style="font-size:20px;font-weight:700;letter-spacing:0.34em;color:#FBCFE8;margin-top:2px;">ADAPTIVE</span>' if bid == "vis-hdr10p-adapt" else ""
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            {svg_hdr_ribbon(74)}
            <div style="display:flex;flex-direction:column;align-items:flex-start;line-height:0.9;">
              <div style="display:flex;align-items:baseline;">
                <span class="f-din" style="font-size:74px;font-weight:700;letter-spacing:0.06em;color:#FFFFFF;line-height:0.95;">HDR</span>
                <span class="f-wide" style="font-size:50px;margin-left:4px;background:linear-gradient(135deg,#FF5E7E 0%,#FCD34D 45%,#2EC4B6 80%,#818CF8 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;line-height:0.95;">10+</span>
              </div>
              {sub_ad}
            </div>
          </div>
        </div>"""

    if bid == "vis-hdr-vivid":
        return """<div class="wrap" id="badge">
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
        return """<div class="wrap" id="badge">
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

    if bid == "vis-ai":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:12px;">
            <svg width="58" height="58" viewBox="0 0 58 58" fill="none">
              <path d="M29 4L35 23L54 29L35 35L29 54L23 35L4 29L23 23L29 4Z" fill="url(#sg-prism)"/>
              <circle cx="48" cy="12" r="4" fill="#67E8F9"/>
            </svg>
            <div style="display:flex;flex-direction:column;line-height:0.9;">
              <span class="f-wide" style="font-size:58px;background:linear-gradient(90deg,#FFFFFF,#C4B5FD,#22D3EE);-webkit-background-clip:text;-webkit-text-fill-color:transparent;letter-spacing:0.04em;">AI 4K</span>
              <span class="f-din" style="font-size:18px;font-weight:700;letter-spacing:0.26em;color:#67E8F9;margin-top:4px;">NEURAL UPSCALE</span>
            </div>
          </div>
        </div>"""

    if bid in ("vis-3d-hsbs", "vis-3d-hou", "vis-3d"):
        sub_l = {"vis-3d-hsbs": ("HALF", "SBS"), "vis-3d-hou": ("HALF", "OU"), "vis-3d": ("STEREO", "MVC")}[bid]
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <span class="f-wide" style="font-size:84px;line-height:0.9;color:#FFFFFF;text-shadow:-5px 0 0 #22D3EE, 5px 0 0 #F43F5E;letter-spacing:0.04em;">3D</span>
            <div style="display:flex;flex-direction:column;line-height:1;margin-left:6px;">
              <span class="f-din" style="font-size:22px;font-weight:800;color:#22D3EE;letter-spacing:0.12em;">{sub_l[0]}</span>
              <span class="f-din" style="font-size:24px;font-weight:800;color:#FB7185;letter-spacing:0.12em;">{sub_l[1]}</span>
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
    # 5. DOLBY VISION PROFILES
    # =========================================================================
    if grp == "gdv":
        cfg = {
            "dv-p7-fel": ("P7", "FEL", "linear-gradient(135deg,#FF5E9C 0%,#FCD34D 50%,#38BDF8 100%)", "#FDE68A"),
            "dv-p7-mel": ("P7", "MEL", "linear-gradient(135deg,#E879F9 0%,#818CF8 100%)", "#E9D5FF"),
            "dv-p7":     ("P7", "",    "linear-gradient(135deg,#FCD34D 0%,#34D399 55%,#C084FC 100%)", "#E9D5FF"),
            "dv-p81":    ("P8.1", "",  "linear-gradient(135deg,#FFFFFF 0%,#C4B5FD 55%,#F5C451 100%)", "#DDD6FE"),
            "dv-p84":    ("P8.4", "",  "linear-gradient(135deg,#FFFFFF 0%,#6EE7B7 55%,#818CF8 100%)", "#A7F3D0"),
            "dv-p8":     ("P8", "",    "linear-gradient(180deg,#FFFFFF 0%,#C4B5FD 100%)", "#DDD6FE"),
            "dv-p5":     ("P5", "",    "linear-gradient(180deg,#FFFFFF 0%,#7DD3FC 100%)", "#BAE6FD"),
            "dv-p4":     ("P4", "",    "linear-gradient(180deg,#E2E8F0 0%,#94A3B8 100%)", "#CBD5E1"),
        }
        pnum, layer, pgrad, lcol = cfg[bid]
        layer_badge = f'<span class="f-wide" style="font-size:21px;background:{pgrad};color:#0A0D16;padding:3px 9px;border-radius:6px;letter-spacing:0.06em;margin-top:4px;line-height:1;">{layer}</span>' if layer else ""
        pfs = "40px" if len(pnum) > 2 else "46px"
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
              <span class="f-wide" style="font-size:{pfs};line-height:0.9;background:{pgrad};-webkit-background-clip:text;-webkit-text-fill-color:transparent;">{pnum}</span>
              {layer_badge}
            </div>
          </div>
        </div>"""

    # =========================================================================
    # 6. VIDEO CODEC
    # =========================================================================
    if bid == "vc-vvc":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <span class="f-wide" style="font-size:66px;background:linear-gradient(135deg,#FFFFFF,#22D3EE,#C084FC);-webkit-background-clip:text;-webkit-text-fill-color:transparent;letter-spacing:0.03em;line-height:1;">VVC</span>
            <span class="f-wide" style="background:linear-gradient(135deg,#22D3EE,#A855F7);color:#060A14;font-size:34px;padding:7px 14px;border-radius:10px;line-height:1;">H.266</span>
          </div>
        </div>"""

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
    # 6B. CONTAINER FORMATS (Frameless Sculptural Media Container Emblems!)
    # =========================================================================
    if grp == "gctn":
        if bid == "ctn-mkv":
            return """<div class="wrap" id="badge">
              <div style="display:inline-flex;align-items:center;gap:12px;">
                <svg width="56" height="64" viewBox="0 0 56 64" fill="none">
                  <defs><linearGradient id="mkvg" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#7DD3FC"/><stop offset="55%" stop-color="#38BDF8"/><stop offset="100%" stop-color="#0284C7"/></linearGradient></defs>
                  <path d="M10 4H36L50 18V54C50 57.3 47.3 60 44 60H10C6.7 60 4 57.3 4 54V10C4 6.7 6.7 4 10 4Z" stroke="url(#mkvg)" stroke-width="4.5" fill="rgba(56,189,248,0.12)" stroke-linejoin="round"/>
                  <path d="M35 4V19H50" stroke="#7DD3FC" stroke-width="4" stroke-linejoin="round"/>
                  <polygon points="21,26 37,36 21,46" fill="#FFFFFF"/>
                </svg>
                <div style="display:flex;flex-direction:column;line-height:0.88;">
                  <span class="f-wide" style="font-size:66px;background:linear-gradient(180deg,#FFFFFF 0%,#BAE6FD 58%,#38BDF8 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;letter-spacing:0.03em;">MKV</span>
                  <span class="f-din" style="font-size:18px;font-weight:700;letter-spacing:0.26em;color:#7DD3FC;margin-top:4px;">MATROSKA</span>
                </div>
              </div>
            </div>"""

        if bid == "ctn-mp4":
            return """<div class="wrap" id="badge">
              <div style="display:inline-flex;align-items:center;gap:12px;">
                <svg width="56" height="64" viewBox="0 0 56 64" fill="none">
                  <defs><linearGradient id="mp4g" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#93C5FD"/><stop offset="100%" stop-color="#2563EB"/></linearGradient></defs>
                  <path d="M10 4H36L50 18V54C50 57.3 47.3 60 44 60H10C6.7 60 4 57.3 4 54V10C4 6.7 6.7 4 10 4Z" stroke="url(#mp4g)" stroke-width="4.5" fill="rgba(59,130,246,0.14)" stroke-linejoin="round"/>
                  <path d="M35 4V19H50" stroke="#93C5FD" stroke-width="4" stroke-linejoin="round"/>
                  <polygon points="21,26 37,36 21,46" fill="#60A5FA"/>
                </svg>
                <div style="display:flex;flex-direction:column;line-height:0.88;">
                  <div style="display:flex;align-items:baseline;">
                    <span class="f-wide" style="font-size:66px;color:#FFFFFF;letter-spacing:0.02em;">MP</span>
                    <span class="f-wide" style="font-size:68px;background:linear-gradient(180deg,#93C5FD 0%,#3B82F6 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;">4</span>
                  </div>
                  <span class="f-din" style="font-size:18px;font-weight:700;letter-spacing:0.28em;color:#93C5FD;margin-top:4px;">MPEG-4</span>
                </div>
              </div>
            </div>"""

        if bid == "ctn-m2ts":
            return """<div class="wrap" id="badge">
              <div style="display:inline-flex;align-items:center;gap:12px;">
                <svg width="58" height="58" viewBox="0 0 58 58" fill="none">
                  <defs><linearGradient id="m2g" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#A5B4FC"/><stop offset="100%" stop-color="#38BDF8"/></linearGradient></defs>
                  <circle cx="29" cy="29" r="24" stroke="url(#m2g)" stroke-width="4.5" fill="rgba(99,102,241,0.12)"/>
                  <circle cx="29" cy="29" r="8" stroke="#FFFFFF" stroke-width="3.5"/>
                  <path d="M39 14L34 22M19 44L24 36" stroke="#7DD3FC" stroke-width="3.5" stroke-linecap="round"/>
                </svg>
                <div style="display:flex;flex-direction:column;line-height:0.88;">
                  <span class="f-wide" style="font-size:60px;background:linear-gradient(180deg,#FFFFFF 0%,#C7D2FE 60%,#38BDF8 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;letter-spacing:0.02em;">M2TS</span>
                  <span class="f-din" style="font-size:18px;font-weight:700;letter-spacing:0.24em;color:#A5B4FC;margin-top:4px;">BD STREAM</span>
                </div>
              </div>
            </div>"""

        if bid == "ctn-iso":
            return """<div class="wrap" id="badge">
              <div style="display:inline-flex;align-items:center;gap:12px;">
                <svg width="58" height="58" viewBox="0 0 58 58" fill="none">
                  <circle cx="29" cy="29" r="24" stroke="url(#sg-gold)" stroke-width="4.8" fill="rgba(245,196,81,0.12)"/>
                  <circle cx="29" cy="29" r="8.5" stroke="#FFF7D1" stroke-width="3.5"/>
                  <path d="M16 18L23 24M42 40L35 34" stroke="#F5C451" stroke-width="3.5" stroke-linecap="round"/>
                </svg>
                <div style="display:flex;flex-direction:column;line-height:0.88;">
                  <span class="f-wide" style="font-size:66px;background:linear-gradient(180deg,#FFFBEB 0%,#FDE047 50%,#D97706 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;letter-spacing:0.06em;">ISO</span>
                  <span class="f-din" style="font-size:18px;font-weight:700;letter-spacing:0.24em;color:#FDE68A;margin-top:4px;">DISC IMAGE</span>
                </div>
              </div>
            </div>"""

        if bid == "ctn-mov":
            return """<div class="wrap" id="badge">
              <div style="display:inline-flex;align-items:center;gap:12px;">
                <svg width="56" height="56" viewBox="0 0 56 56" fill="none">
                  <circle cx="28" cy="28" r="22" stroke="#E2E8F0" stroke-width="4.8" fill="rgba(226,232,240,0.08)"/>
                  <circle cx="28" cy="28" r="10" fill="#38BDF8"/>
                  <path d="M35 35L49 49" stroke="#38BDF8" stroke-width="5.5" stroke-linecap="round"/>
                </svg>
                <div style="display:flex;flex-direction:column;line-height:0.88;">
                  <span class="f-wide" style="font-size:64px;color:#F8FAFC;letter-spacing:0.04em;">MOV</span>
                  <span class="f-din" style="font-size:18px;font-weight:700;letter-spacing:0.24em;color:#7DD3FC;margin-top:4px;">QUICKTIME</span>
                </div>
              </div>
            </div>"""

        if bid == "ctn-ts":
            return """<div class="wrap" id="badge">
              <div style="display:inline-flex;align-items:center;gap:12px;">
                <svg width="52" height="58" viewBox="0 0 52 58" fill="none">
                  <path d="M6 42L24 29L6 16" stroke="#34D399" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>
                  <path d="M24 42L44 29L24 16" stroke="#38BDF8" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>
                </svg>
                <div style="display:flex;flex-direction:column;line-height:0.88;">
                  <span class="f-wide" style="font-size:66px;background:linear-gradient(180deg,#FFFFFF 0%,#6EE7B7 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;letter-spacing:0.04em;">TS</span>
                  <span class="f-din" style="font-size:18px;font-weight:700;letter-spacing:0.24em;color:#6EE7B7;margin-top:4px;">MPEG-TS</span>
                </div>
              </div>
            </div>"""

        if bid == "ctn-strm":
            return """<div class="wrap" id="badge">
              <div style="display:inline-flex;align-items:center;gap:12px;">
                <svg width="62" height="52" viewBox="0 0 62 52" fill="none">
                  <defs><linearGradient id="strg" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#C084FC"/><stop offset="100%" stop-color="#38BDF8"/></linearGradient></defs>
                  <path d="M16 42H46C52.6 42 58 36.8 58 30.4C58 24.4 53.3 19.4 47.4 18.8C45.3 10.8 38 5 29.3 5C19.6 5 11.7 12.2 10.6 21.5C6.2 23 3 27.1 3 32C3 37.5 7.5 42 13 42H16Z" stroke="url(#strg)" stroke-width="4.5" fill="rgba(167,139,250,0.14)" stroke-linejoin="round"/>
                  <polygon points="26,20 39,27 26,34" fill="#FFFFFF"/>
                </svg>
                <div style="display:flex;flex-direction:column;line-height:0.88;">
                  <span class="f-wide" style="font-size:60px;background:linear-gradient(135deg,#FFFFFF 0%,#C4B5FD 55%,#38BDF8 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;letter-spacing:0.03em;">STRM</span>
                  <span class="f-din" style="font-size:18px;font-weight:700;letter-spacing:0.28em;color:#C4B5FD;margin-top:4px;">CLOUD</span>
                </div>
              </div>
            </div>"""

        # ctn-webm / ctn-avi / ctn-flv
        lbl = html_lib.escape(badge["label"])
        sub = html_lib.escape(badge.get("sub", ""))
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:12px;">
            <svg width="52" height="60" viewBox="0 0 56 64" fill="none">
              <path d="M10 4H36L50 18V54C50 57.3 47.3 60 44 60H10C6.7 60 4 57.3 4 54V10C4 6.7 6.7 4 10 4Z" stroke="{accent}" stroke-width="4.5" fill="rgba(255,255,255,0.06)" stroke-linejoin="round"/>
              <path d="M35 4V19H50" stroke="{accent}" stroke-width="4" stroke-linejoin="round"/>
              <polygon points="21,26 37,36 21,46" fill="{accent}"/>
            </svg>
            <div style="display:flex;flex-direction:column;line-height:0.88;">
              <span class="f-wide" style="font-size:62px;color:#F8FAFC;letter-spacing:0.04em;">{lbl}</span>
              <span class="f-din" style="font-size:18px;font-weight:700;letter-spacing:0.24em;color:{accent};margin-top:4px;">{sub}</span>
            </div>
          </div>
        </div>"""

    # =========================================================================
    # 7. BIT DEPTH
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
    # 8. COLOR SPACE & CHROMA SUBSAMPLING (CIE Gamut Triangle + Chroma Matrix!)
    # =========================================================================
    if grp == "gcs":
        if bid in ("cs-bt2020", "cs-dcip3", "cs-bt709"):
            lbl = badge["label"]
            sub = badge["sub"]
            return f"""<div class="wrap" id="badge">
              <div style="display:inline-flex;align-items:center;gap:12px;">
                <svg width="60" height="58" viewBox="0 0 60 58" fill="none">
                  <polygon points="30,4 56,52 4,52" stroke="url(#sg-prism)" stroke-width="5" stroke-linejoin="round" fill="rgba(255,255,255,0.06)"/>
                  <circle cx="30" cy="11" r="4.5" fill="#34D399"/>
                  <circle cx="11" cy="48" r="4.5" fill="#38BDF8"/>
                  <circle cx="49" cy="48" r="4.5" fill="#F43F5E"/>
                </svg>
                <div style="display:flex;flex-direction:column;line-height:0.9;">
                  <span class="f-wide" style="font-size:52px;color:#FFFFFF;letter-spacing:0.02em;">{lbl}</span>
                  <span class="f-din" style="font-size:18px;font-weight:700;letter-spacing:0.26em;color:{accent};margin-top:4px;">{sub} GAMUT</span>
                </div>
              </div>
            </div>"""
        else:
            # 4:4:4 / 4:2:2 pixel-chroma sampling grid!
            lbl = badge["label"]
            cols = ["#F43F5E", "#F5C451", "#34D399", "#38BDF8"] if bid == "cs-444" else ["#34D399", "#34D399", "#38BDF8", "#38BDF8"]
            dots = "".join(f'<rect x="{(i%4)*14}" y="{(i//4)*16}" width="10" height="12" rx="2.5" fill="{cols[i%4]}"/>' for i in range(8))
            return f"""<div class="wrap" id="badge">
              <div style="display:inline-flex;align-items:center;gap:12px;">
                <svg width="54" height="32" viewBox="0 0 54 32">{dots}</svg>
                <div style="display:flex;flex-direction:column;line-height:0.9;">
                  <span class="f-wide" style="font-size:56px;color:#FFFFFF;letter-spacing:0.04em;">{lbl}</span>
                  <span class="f-din" style="font-size:16px;font-weight:700;letter-spacing:0.22em;color:{accent};margin-top:4px;">CHROMA</span>
                </div>
              </div>
            </div>"""

    # =========================================================================
    # 9. AUDIO CODECS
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

    if bid == "aud-auro3d":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:12px;">
            <svg width="62" height="62" viewBox="0 0 64 64" fill="none">
              <path d="M8 48C8 24 20 10 32 10C44 10 56 24 56 48" stroke="#F5C451" stroke-width="4.5" stroke-linecap="round"/>
              <path d="M16 48C16 32 23 22 32 22C41 22 48 32 48 48" stroke="#F43F5E" stroke-width="4" stroke-linecap="round"/>
              <circle cx="32" cy="44" r="6" fill="#FFFFFF"/>
            </svg>
            <div style="display:flex;align-items:baseline;">
              <span class="f-wide" style="font-size:56px;color:#FFFFFF;letter-spacing:0.06em;line-height:0.95;">AURO</span>
              <span class="f-wide" style="font-size:56px;background:linear-gradient(135deg,#FDE68A,#F43F5E);-webkit-background-clip:text;-webkit-text-fill-color:transparent;margin-left:6px;line-height:0.95;">3D</span>
            </div>
          </div>
        </div>"""

    if bid == "aud-truehd":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;line-height:1;">
            <span class="f-wide" style="font-size:66px;color:#1CB5F0;letter-spacing:0.01em;">TRUE</span>
            <span class="f-wide" style="background:linear-gradient(180deg,#38BDF8,#0284C7);color:#06121E;font-size:66px;padding:5px 14px;border-radius:8px;margin-left:5px;">HD</span>
          </div>
        </div>"""

    if bid in ("aud-ac4", "aud-ddp", "aud-dd-ex", "aud-dd"):
        sub_map = {
            "aud-ac4":   ("AC-4", "#67E8F9"),
            "aud-ddp":   ("DIGITAL PLUS", "#A5B4FC"),
            "aud-dd-ex": ("DIGITAL EX", "#CBD5E1"),
            "aud-dd":    ("DIGITAL", "#CBD5E1"),
        }
        st, sc = sub_map[bid]
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;flex-direction:column;align-items:center;">
            <div style="display:flex;align-items:center;gap:10px;">
              {svg_dolby_dd(48, "#FFFFFF")}
              <span class="f-gill" style="font-size:56px;font-weight:700;color:#FFFFFF;line-height:0.88;">Dolby</span>
            </div>
            <span class="f-din" style="font-size:21px;font-weight:700;letter-spacing:0.24em;margin-right:-0.24em;color:{sc};margin-top:6px;">{st}</span>
          </div>
        </div>"""

    if bid in ("aud-dtsx-ma", "aud-dtsx"):
        ma_tag = '<span class="f-gill" style="font-size:22px;font-weight:700;color:#FDE68A;letter-spacing:0.08em;margin-left:8px;border-left:2.5px solid #F59E0B;padding-left:10px;line-height:1.1;">Master<br>Audio</span>' if bid == "aud-dtsx-ma" else ""
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:8px;">
            <span class="f-wide" style="font-size:74px;color:#FFFFFF;letter-spacing:-0.04em;line-height:0.85;">dts</span>
            <svg width="68" height="72" viewBox="0 0 68 72" fill="none">
              <defs><linearGradient id="dxg" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#FFE066"/><stop offset="50%" stop-color="#FF9F1C"/><stop offset="100%" stop-color="#EA580C"/></linearGradient></defs>
              <path d="M8 6L24 6L60 66H44L8 6Z" fill="url(#dxg)"/>
              <path d="M58 6L43 6L8 66H23L58 6Z" fill="url(#dxg)" opacity="0.92"/>
            </svg>
            {ma_tag}
          </div>
        </div>"""

    if bid in ("aud-dtshd-ma", "aud-dtshd-hra", "aud-dtshd", "aud-dts-9624", "aud-dts-neo", "aud-dts-es", "aud-dts"):
        sub_map = {
            "aud-dtshd-ma":  ("dts-HD", "Master Audio"),
            "aud-dtshd-hra": ("dts-HD", "High Resolution"),
            "aud-dtshd":     ("dts-HD", ""),
            "aud-dts-9624":  ("dts", "96 / 24"),
            "aud-dts-neo":   ("dts", "Neo:X"),
            "aud-dts-es":    ("dts-ES", ""),
            "aud-dts":       ("dts", ""),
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

    if bid in ("aud-dsd", "aud-lpcm", "aud-flac", "aud-alac", "aud-ape", "aud-wav"):
        hmap = {
            "aud-dsd":  ("DSD",  "SACD DIRECT", "#F5C451"),
            "aud-lpcm": ("LPCM", "UNCOMPRESSED", "#F5C451"),
            "aud-flac": ("FLAC", "LOSSLESS", "#F5C451"),
            "aud-alac": ("ALAC", "APPLE LOSSLESS", "#F472B6"),
            "aud-ape":  ("APE",  "MONKEY'S AUDIO", "#FBBF24"),
            "aud-wav":  ("WAV",  "STUDIO PCM", "#38BDF8"),
        }
        lbl, sub, col = hmap[bid]
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:12px;">
            <div style="display:flex;flex-direction:column;border:2.5px solid {col};border-radius:8px;overflow:hidden;line-height:1;">
              <span class="f-wide" style="background:#0B0E16;color:{col};font-size:18px;padding:4px 9px;letter-spacing:0.06em;text-align:center;">Hi-Res</span>
              <span class="f-wide" style="background:{col};color:#090C12;font-size:17px;padding:4px 9px;letter-spacing:0.08em;text-align:center;">AUDIO</span>
            </div>
            <div style="display:flex;flex-direction:column;line-height:0.9;">
              <span class="f-wide" style="font-size:58px;background:linear-gradient(180deg,#FFFFFF,{col});-webkit-background-clip:text;-webkit-text-fill-color:transparent;letter-spacing:0.04em;">{lbl}</span>
              <span class="f-din" style="font-size:16px;font-weight:700;letter-spacing:0.18em;color:{col};margin-top:4px;">{sub}</span>
            </div>
          </div>
        </div>"""

    if grp == "ga":
        lbl = badge["label"]
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:8px;">
            <span class="f-wide" style="font-size:64px;color:#F8FAFC;letter-spacing:0.04em;line-height:0.9;">{lbl}</span>
            <span style="width:12px;height:12px;border-radius:50%;background:{accent};align-self:flex-end;margin-bottom:10px;"></span>
          </div>
        </div>"""

    # =========================================================================
    # 10. AUDIO CHANNELS
    # =========================================================================
    if grp == "gc":
        hdots = 4 if bid in ("ch-916", "ch-914") else (3 if bid in ("ch-714", "ch-712", "ch-514", "ch-512") else 0)
        col = "#F5C451" if bid in ("ch-916", "ch-914", "ch-714", "ch-712", "ch-71") else ("#38BDF8" if bid in ("ch-514", "ch-512", "ch-51", "ch-61") else "#94A3B8")
        return f'<div class="wrap" id="badge">{svg_surround_dome(badge["label"], col, hdots)}</div>'

    # =========================================================================
    # 11. FRAME RATE
    # =========================================================================
    if grp == "gfps":
        num = badge["label"]
        is_hi = num in ("144", "120", "90", "60", "50")
        gtxt = "linear-gradient(180deg,#FFFFFF 0%,#BAE6FD 65%,#38BDF8 100%)" if is_hi else "linear-gradient(180deg,#FFFFFF 0%,#CBD5E1 100%)"
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:flex-start;line-height:0.84;">
            <span class="f-wide" style="font-size:84px;font-style:italic;letter-spacing:-0.02em;background:{gtxt};-webkit-background-clip:text;-webkit-text-fill-color:transparent;padding-right:18px;">{num}</span>
            <span class="f-wide" style="font-size:26px;color:{accent};letter-spacing:0.06em;margin-top:8px;margin-left:2px;">FPS</span>
          </div>
        </div>"""

    # =========================================================================
    # 12. EDITION & IMAX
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
            <svg width="24" height="78" viewBox="0 0 24 78" fill="none"><path d="M22 4H6V74H22" stroke="#38BDF8" stroke-width="5.5" stroke-linecap="square"/></svg>
            <div style="display:flex;flex-direction:column;align-items:center;line-height:0.9;">
              <span class="f-wide" style="font-size:38px;color:#FFFFFF;letter-spacing:0.1em;">OPEN</span>
              <span class="f-din" style="font-size:30px;font-weight:700;color:#7DD3FC;letter-spacing:0.16em;margin-top:3px;">MATTE</span>
            </div>
            <svg width="24" height="78" viewBox="0 0 24 78" fill="none"><path d="M2 4H18V74H2" stroke="#38BDF8" stroke-width="5.5" stroke-linecap="square"/></svg>
          </div>
        </div>"""

    if bid == "ed-criterion":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:12px;">
            <svg width="64" height="64" viewBox="0 0 64 64" fill="none"><path d="M51 19A24 24 0 1 0 51 45" stroke="#F5C451" stroke-width="9" stroke-linecap="butt"/></svg>
            <div style="display:flex;flex-direction:column;line-height:0.95;">
              <span class="f-serif" style="font-size:44px;font-weight:700;letter-spacing:0.08em;color:#FFFFFF;">CRITERION</span>
              <span class="f-din" style="font-size:17px;font-weight:600;letter-spacing:0.32em;color:#F5C451;margin-top:4px;">COLLECTION</span>
            </div>
          </div>
        </div>"""

    if bid == "ed-film":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:12px;">
            <svg width="58" height="58" viewBox="0 0 58 58" fill="none">
              <rect x="4" y="8" width="50" height="42" rx="4" stroke="#F5C451" stroke-width="3.5"/>
              <rect x="10" y="13" width="6" height="6" fill="#F5C451"/><rect x="26" y="13" width="6" height="6" fill="#F5C451"/><rect x="42" y="13" width="6" height="6" fill="#F5C451"/>
              <rect x="10" y="39" width="6" height="6" fill="#F5C451"/><rect x="26" y="39" width="6" height="6" fill="#F5C451"/><rect x="42" y="39" width="6" height="6" fill="#F5C451"/>
            </svg>
            <div style="display:flex;flex-direction:column;line-height:0.9;">
              <span class="f-wide" style="font-size:50px;color:#FFFBEB;letter-spacing:0.05em;">35MM</span>
              <span class="f-din" style="font-size:18px;font-weight:700;letter-spacing:0.26em;color:#F5C451;margin-top:4px;">FILM SCAN</span>
            </div>
          </div>
        </div>"""

    if bid == "ed-seadex":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <svg width="56" height="56" viewBox="0 0 56 56" fill="none">
              <polygon points="28,4 52,28 28,52 4,28" stroke="#22D3EE" stroke-width="4.5" fill="rgba(34,211,238,0.14)"/>
              <path d="M16 30C22 22 34 36 40 26" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>
            </svg>
            <span class="f-wide" style="font-size:54px;background:linear-gradient(90deg,#FFFFFF,#22D3EE,#3B82F6);-webkit-background-clip:text;-webkit-text-fill-color:transparent;letter-spacing:0.05em;line-height:1;">SeaDex</span>
          </div>
        </div>"""

    if bid == "ed-bw":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;border:3px solid #FFFFFF;border-radius:8px;overflow:hidden;line-height:1;">
            <span class="f-wide" style="background:#FFFFFF;color:#050608;font-size:48px;padding:6px 14px;letter-spacing:0.04em;">B&amp;W</span>
            <span class="f-serif" style="background:#0A0C10;color:#FFFFFF;font-size:44px;font-weight:700;padding:6px 16px;letter-spacing:0.12em;">NOIR</span>
          </div>
        </div>"""

    if grp == "ged":
        lbl = html_lib.escape(badge["label"])
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;flex-direction:column;align-items:center;">
            <span class="f-serif" style="font-size:44px;font-weight:700;letter-spacing:0.08em;background:linear-gradient(180deg,#FFFFFF,{accent});-webkit-background-clip:text;-webkit-text-fill-color:transparent;line-height:1;">{lbl}</span>
            <div style="display:flex;align-items:center;gap:8px;margin-top:6px;width:100%;">
              <span style="flex:1;height:2px;background:linear-gradient(90deg,transparent,{accent});"></span>
              <span style="color:{accent};font-size:14px;">✦</span>
              <span style="flex:1;height:2px;background:linear-gradient(90deg,{accent},transparent);"></span>
            </div>
          </div>
        </div>"""

    # =========================================================================
    # 13. STREAMING PLATFORMS (26 Authentic Brand Logos!)
    # =========================================================================
    if bid == "sp-bcore":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;flex-direction:column;align-items:center;line-height:0.88;">
            <span class="f-serif" style="font-size:20px;font-weight:700;letter-spacing:0.42em;margin-right:-0.42em;color:#F5C451;">SONY</span>
            <span class="f-wide" style="font-size:48px;color:#FFFFFF;letter-spacing:0.08em;margin-top:3px;">BRAVIA <span style="color:#38BDF8;">CORE</span></span>
          </div>
        </div>"""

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
          <div style="display:inline-flex;flex-direction:column;align-items:center;">
            <svg width="168" height="32" viewBox="0 0 168 32" fill="none" style="margin-bottom:-10px;">
              <defs><linearGradient id="dsg" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="#38BDF8" stop-opacity="0"/><stop offset="55%" stop-color="#38BDF8"/><stop offset="100%" stop-color="#FFFFFF"/></linearGradient></defs>
              <path d="M12 28C48 2 118 2 152 24" stroke="url(#dsg)" stroke-width="4" stroke-linecap="round"/>
            </svg>
            <div style="display:flex;align-items:baseline;">
              <span class="f-serif" style="font-size:58px;font-weight:700;font-style:italic;color:#FFFFFF;line-height:0.95;">Disney</span>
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
            <span class="f-gill" style="font-size:58px;font-weight:700;color:#FFFFFF;line-height:0.86;">prime</span>
            <svg width="136" height="24" viewBox="0 0 136 24" fill="none" style="margin-top:2px;">
              <path d="M12 6C44 22 92 22 122 8" stroke="#00A8E1" stroke-width="5.5" stroke-linecap="round"/>
              <path d="M111 4L126 7L119 20" stroke="#00A8E1" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
            </svg>
          </div>
        </div>"""

    if bid == "sp-ma":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <span class="f-wide" style="background:linear-gradient(135deg,#38BDF8,#2563EB);color:#FFFFFF;font-size:44px;padding:7px 14px;border-radius:12px;line-height:1;">MA</span>
            <div style="display:flex;flex-direction:column;line-height:1;">
              <span class="f-din" style="font-size:24px;font-weight:800;color:#FFFFFF;letter-spacing:0.08em;">MOVIES</span>
              <span class="f-din" style="font-size:20px;font-weight:700;color:#7DD3FC;letter-spacing:0.08em;">ANYWHERE</span>
            </div>
          </div>
        </div>"""

    if bid == "sp-itunes":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <svg width="52" height="52" viewBox="0 0 52 52" fill="none">
              <circle cx="26" cy="26" r="24" fill="url(#sg-prism)"/>
              <path d="M21 35V18L36 15V32" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
              <circle cx="17.5" cy="35" r="4.5" fill="#FFFFFF"/><circle cx="32.5" cy="32" r="4.5" fill="#FFFFFF"/>
            </svg>
            <span class="f-gill" style="font-size:60px;font-weight:700;color:#FFFFFF;line-height:0.9;">iTunes</span>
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
            <span class="f-gill" style="font-size:62px;font-weight:700;color:#FFFFFF;line-height:0.9;">peacock</span>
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
            <span class="f-gill" style="font-size:48px;font-weight:700;color:#FB923C;line-height:0.95;">crunchyroll</span>
          </div>
        </div>"""

    if bid == "sp-youtube":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:12px;">
            <svg width="68" height="48" viewBox="0 0 68 48" fill="none">
              <rect x="2" y="2" width="64" height="44" rx="13" fill="#FF0033"/>
              <polygon points="27,14 47,24 27,34" fill="#FFFFFF"/>
            </svg>
            <span class="f-din" style="font-size:60px;font-weight:800;color:#FFFFFF;letter-spacing:-0.02em;line-height:0.95;">YouTube</span>
          </div>
        </div>"""

    if bid == "sp-mubi":
        # Iconic 7-dot MUBI art-house cinema grid!
        mdots = [(10,12),(26,12),(10,28),(26,28),(42,28),(10,44),(26,44)]
        msvg = "".join(f'<circle cx="{x}" cy="{y}" r="6.2" fill="#FFFFFF"/>' for x, y in mdots)
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:12px;">
            <svg width="52" height="56" viewBox="0 0 52 56">{msvg}</svg>
            <span class="f-wide" style="font-size:64px;color:#FFFFFF;letter-spacing:0.08em;line-height:0.9;">MUBI</span>
          </div>
        </div>"""

    if bid == "sp-bbc":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <div style="display:flex;gap:4px;">
              <span class="f-wide" style="background:#FFFFFF;color:#080A10;font-size:32px;padding:4px 9px;border-radius:4px;line-height:1;">B</span>
              <span class="f-wide" style="background:#FFFFFF;color:#080A10;font-size:32px;padding:4px 9px;border-radius:4px;line-height:1;">B</span>
              <span class="f-wide" style="background:#FFFFFF;color:#080A10;font-size:32px;padding:4px 9px;border-radius:4px;line-height:1;">C</span>
            </div>
            <span class="f-gill" style="font-size:52px;font-weight:700;color:#FF4C98;line-height:0.95;">iPlayer</span>
          </div>
        </div>"""

    if bid == "sp-nhk":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:6px;">
            <span class="f-wide" style="border:3.5px solid #FFFFFF;border-radius:50%;color:#FFFFFF;font-size:44px;padding:4px 16px;font-style:italic;line-height:1;">N</span>
            <span class="f-wide" style="border:3.5px solid #FFFFFF;border-radius:50%;color:#FFFFFF;font-size:44px;padding:4px 16px;font-style:italic;line-height:1;">H</span>
            <span class="f-wide" style="border:3.5px solid #FFFFFF;border-radius:50%;color:#FFFFFF;font-size:44px;padding:4px 16px;font-style:italic;line-height:1;">K</span>
          </div>
        </div>"""

    if bid == "sp-wowow":
        return """<div class="wrap" id="badge">
          <span class="f-wide" style="font-size:62px;background:linear-gradient(180deg,#FFFFFF,#38BDF8);-webkit-background-clip:text;-webkit-text-fill-color:transparent;letter-spacing:0.06em;line-height:0.95;">WOWOW</span>
        </div>"""

    if bid == "sp-amc":
        return """<div class="wrap" id="badge">
          <span class="f-wide" style="font-size:68px;color:#FFFFFF;letter-spacing:0.04em;line-height:0.9;">amc<span style="color:#22D3EE;">+</span></span>
        </div>"""

    if bid == "sp-showtime":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;">
            <span class="f-wide" style="background:#E11D48;color:#FFFFFF;font-size:42px;padding:8px 16px;border-radius:999px;letter-spacing:0.03em;line-height:1;">SHO</span>
            <span class="f-wide" style="color:#FFFFFF;font-size:44px;letter-spacing:0.04em;margin-left:4px;line-height:1;">WTIME</span>
          </div>
        </div>"""

    if bid == "sp-starz":
        return """<div class="wrap" id="badge">
          <span class="f-wide" style="font-size:66px;letter-spacing:0.12em;background:linear-gradient(180deg,#FFFFFF,#94A3B8);-webkit-background-clip:text;-webkit-text-fill-color:transparent;line-height:0.95;">STARZ</span>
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
            <span class="f-gill" style="font-size:56px;font-weight:700;color:#FB7299;line-height:0.95;">bilibili</span>
          </div>
        </div>"""

    if bid == "sp-iqiyi":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <span class="f-wide" style="background:#00CC4C;color:#041A0A;font-size:42px;padding:7px 14px;border-radius:12px;line-height:1;">iQIYI</span>
            <span class="f-cjk" style="font-size:46px;font-weight:900;color:#FFFFFF;line-height:1;">爱奇艺</span>
          </div>
        </div>"""

    if bid == "sp-wetv":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <svg width="54" height="54" viewBox="0 0 54 54" fill="none">
              <path d="M10 8L46 27L10 46V8Z" fill="url(#sg-prism)"/>
              <polygon points="18,18 36,27 18,36" fill="#FFFFFF"/>
            </svg>
            <span class="f-cjk" style="font-size:48px;font-weight:900;color:#FFFFFF;line-height:1;letter-spacing:0.03em;">腾讯视频</span>
          </div>
        </div>"""

    if bid == "sp-youku":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <svg width="58" height="54" viewBox="0 0 58 54" fill="none">
              <path d="M10 12L29 27L10 42" stroke="#38BDF8" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round"/>
              <path d="M48 12L29 27L48 42" stroke="#F43F5E" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round"/>
            </svg>
            <span class="f-cjk" style="font-size:48px;font-weight:900;color:#FFFFFF;line-height:1;letter-spacing:0.06em;">优酷</span>
          </div>
        </div>"""

    if bid == "sp-mgtv":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <span class="f-wide" style="background:linear-gradient(135deg,#FACC15,#F97316);color:#1A0D04;font-size:42px;padding:7px 14px;border-radius:12px;line-height:1;">MGTV</span>
            <span class="f-cjk" style="font-size:46px;font-weight:900;color:#FDBA74;line-height:1;">芒果TV</span>
          </div>
        </div>"""

    if bid == "sp-cctv":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:8px;">
            <span class="f-wide" style="font-size:58px;font-style:italic;color:#FFFFFF;letter-spacing:0.02em;line-height:0.95;">CCTV</span>
            <span class="f-wide" style="background:linear-gradient(135deg,#EF4444,#F59E0B);color:#FFFFFF;font-size:44px;padding:5px 12px;border-radius:9px;line-height:1;">4K</span>
          </div>
        </div>"""

    if bid == "sp-viutv":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:7px;">
            <span class="f-wide" style="font-size:62px;color:#FFFFFF;letter-spacing:-0.02em;line-height:0.95;">v<span style="color:#FBBF24;">i</span>u</span>
            <span class="f-wide" style="background:linear-gradient(135deg,#38BDF8,#0099DC);color:#03131D;font-size:44px;padding:6px 13px;border-radius:11px;line-height:1;letter-spacing:0.02em;">TV</span>
          </div>
        </div>"""

    if bid == "sp-tvb":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:8px;">
            <div style="display:flex;gap:4px;align-items:center;">
              <span style="width:12px;height:44px;border-radius:6px;background:#3B82F6;"></span>
              <span style="width:12px;height:44px;border-radius:6px;background:#22C55E;"></span>
              <span style="width:12px;height:44px;border-radius:6px;background:#EF4444;"></span>
            </div>
            <span class="f-wide" style="font-size:60px;color:#FFFFFF;letter-spacing:0.04em;line-height:0.95;">TVB</span>
          </div>
        </div>"""

    if bid == "sp-mytv":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:7px;">
            <span class="f-wide" style="font-size:50px;color:#FFFFFF;line-height:0.95;">myTV</span>
            <span class="f-wide" style="background:linear-gradient(135deg,#F43F5E,#FB923C);color:#FFFFFF;font-size:32px;padding:6px 12px;border-radius:9px;line-height:1;">SUPER</span>
          </div>
        </div>"""

    if bid == "sp-bahamut":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <span class="f-wide" style="background:linear-gradient(135deg,#22D3EE,#0284C7);color:#041522;font-size:34px;padding:7px 12px;border-radius:10px;line-height:1;">BAHA</span>
            <span class="f-cjk" style="font-size:48px;font-weight:900;color:#FFFFFF;line-height:1;">动画疯</span>
          </div>
        </div>"""

    if grp == "gsp":
        lbl = html_lib.escape(badge["label"])
        sub = html_lib.escape(badge.get("sub", ""))
        is_cjk = any("\u4e00" <= ch <= "\u9fff" for ch in badge["label"])
        cls = "f-cjk" if is_cjk else "f-wide"
        fs = "46px" if is_cjk else ("56px" if len(badge["label"]) <= 6 else "46px")
        sub_pill = f'<span class="f-din" style="background:linear-gradient(135deg,{accent},{accent2});color:#080B12;font-size:24px;font-weight:800;padding:5px 10px;border-radius:8px;line-height:1;letter-spacing:0.06em;">{sub}</span>' if sub else ""
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <span style="width:9px;height:52px;border-radius:5px;background:linear-gradient(180deg,{accent},{accent2});"></span>
            <span class="{cls}" style="font-size:{fs};font-weight:900;color:#FFFFFF;line-height:0.95;letter-spacing:0.02em;">{lbl}</span>
            {sub_pill}
          </div>
        </div>"""

    # =========================================================================
    # 14. AUDIO LANGUAGE
    # =========================================================================
    if bid in ("lang-mc", "lang-shangyi", "lang-changyi", "lang-tw", "lang-theatrical-zh", "lang-zh", "lang-yue"):
        cfg = {
            "lang-mc":            ("国粤", "双语", "#F5C451", "#FB7185"),
            "lang-shangyi":       ("上译", "经典", "#F5C451", "#E11D48"),
            "lang-changyi":       ("长译", "经典", "#FB923C", "#E11D48"),
            "lang-tw":            ("台配", "国语", "#38BDF8", "#FB7185"),
            "lang-theatrical-zh": ("公映", "国语", "#F43F5E", "#F5C451"),
            "lang-zh":            ("国语", "配音", "#FB7185", "#E11D48"),
            "lang-yue":           ("粤语", "原声", "#FBBF24", "#D97706"),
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
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <span style="width:9px;height:54px;border-radius:4px;background:linear-gradient(180deg,{accent},{accent2});"></span>
            <span class="f-wide" style="font-size:56px;color:#F8FAFC;letter-spacing:0.06em;line-height:0.95;">{lbl}</span>
          </div>
        </div>"""

    # =========================================================================
    # 15. SUBTITLES (Decoupled Special FX from ASS!)
    # =========================================================================
    if bid == "sub-fx":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <svg width="42" height="42" viewBox="0 0 24 24" fill="none">
              <path d="M12 2L14.5 9.5L22 12L14.5 14.5L12 22L9.5 14.5L2 12L9.5 9.5L12 2Z" fill="url(#sg-gold)"/>
            </svg>
            <span class="f-cjk" style="font-size:50px;font-weight:900;background:linear-gradient(90deg,#FFF5B8 0%,#F5C451 50%,#F472B6 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;line-height:1;letter-spacing:0.04em;">特效字幕</span>
            <span class="f-wide" style="font-size:24px;border:2.5px solid #F5C451;color:#FDE68A;padding:4px 9px;border-radius:7px;line-height:1;">FX</span>
          </div>
        </div>"""

    if bid in ("sub-chs-eng", "sub-cht-eng", "sub-bilingual"):
        t1 = {"sub-chs-eng": "简英", "sub-cht-eng": "繁英", "sub-bilingual": "双语"}[bid]
        t2 = "字幕" if bid == "sub-bilingual" else "双语"
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:8px;">
            <span class="f-cjk" style="font-size:50px;font-weight:900;background:linear-gradient(90deg,{accent},{accent2});-webkit-background-clip:text;-webkit-text-fill-color:transparent;line-height:1;letter-spacing:0.04em;">{t1}</span>
            <span class="f-cjk" style="font-size:44px;font-weight:700;color:#F8FAFC;line-height:1;letter-spacing:0.04em;">{t2}</span>
          </div>
        </div>"""

    if bid in ("sub-official", "sub-chs-cht", "sub-zh"):
        tmap = {"sub-official": ("官译", "中字", "#60A5FA"), "sub-chs-cht": ("简繁", "内封", "#C084FC"), "sub-zh": ("CC", "中文字幕", "#FB7185")}
        a1, a2, ac = tmap[bid]
        cls1 = "f-wide" if a1 == "CC" else "f-cjk"
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <span class="{cls1}" style="background:{ac};color:#0B0D14;font-size:30px;font-weight:900;padding:6px 11px;border-radius:8px;line-height:1;">{a1}</span>
            <span class="f-cjk" style="font-size:48px;font-weight:900;color:#FFFFFF;line-height:1;letter-spacing:0.05em;">{a2}</span>
          </div>
        </div>"""

    if bid == "sub-raw":
        return """<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <span class="f-wide" style="border:3px solid #94A3B8;color:#CBD5E1;font-size:38px;padding:4px 12px;border-radius:8px;line-height:1;">RAW</span>
            <span class="f-cjk" style="font-size:42px;font-weight:800;color:#94A3B8;line-height:1;">无字</span>
          </div>
        </div>"""

    # =========================================================================
    # 16. SUBTITLE FORMAT (ASS/SSA, PGS/SUP, SRT, VOBSUB)
    # =========================================================================
    if grp == "gsfmt":
        cfg = {
            "sfmt-ass": ("ASS", "SSA",    "#67E8F9", "#A78BFA", "linear-gradient(135deg,#FFFFFF 0%,#67E8F9 55%,#C4B5FD 100%)"),
            "sfmt-pgs": ("PGS", "SUP",    "#60A5FA", "#F5C451", "linear-gradient(135deg,#FFFFFF 0%,#93C5FD 55%,#FDE68A 100%)"),
            "sfmt-srt": ("SRT", "SUBRIP", "#34D399", "#38BDF8", "linear-gradient(180deg,#FFFFFF 0%,#A7F3D0 100%)"),
            "sfmt-vob": ("VOBSUB", "DVD", "#94A3B8", "#FBBF24", "linear-gradient(180deg,#F8FAFC 0%,#CBD5E1 100%)"),
        }
        mtxt, stxt, c1, c2, tgrad = cfg[bid]
        mfs = "52px" if len(mtxt) > 4 else "64px"
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <svg width="52" height="44" viewBox="0 0 52 44" fill="none">
              <rect x="3" y="4" width="46" height="36" rx="8" stroke="{c1}" stroke-width="4" fill="rgba(255,255,255,0.06)"/>
              <line x1="12" y1="21" x2="26" y2="21" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>
              <line x1="32" y1="21" x2="40" y2="21" stroke="{c2}" stroke-width="4" stroke-linecap="round"/>
              <line x1="12" y1="30" x2="34" y2="30" stroke="{c1}" stroke-width="4" stroke-linecap="round"/>
            </svg>
            <div style="display:flex;flex-direction:column;line-height:0.88;">
              <span class="f-wide" style="font-size:{mfs};background:{tgrad};-webkit-background-clip:text;-webkit-text-fill-color:transparent;letter-spacing:0.03em;">{mtxt}</span>
              <span class="f-din" style="font-size:18px;font-weight:700;letter-spacing:0.24em;color:{c2};margin-top:4px;">{stxt}</span>
            </div>
          </div>
        </div>"""

    # =========================================================================
    # 18. SUBTITLE MOUNT & ACCESS (内封 / 内嵌 / 外挂 / SDH / FORCED)
    # =========================================================================
    if grp == "gsubm":
        lbl = html_lib.escape(badge["label"])
        sub = html_lib.escape(badge.get("sub", ""))
        is_cjk = any("\u4e00" <= ch <= "\u9fff" for ch in badge["label"])
        cls = "f-cjk" if is_cjk else "f-wide"
        fs = "46px" if is_cjk else "56px"
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <span class="f-wide" style="border:3px solid {accent};color:{accent};font-size:26px;padding:4px 10px;border-radius:8px;line-height:1;">{sub}</span>
            <span class="{cls}" style="font-size:{fs};font-weight:900;color:#FFFFFF;line-height:1;letter-spacing:0.04em;">{lbl}</span>
          </div>
        </div>"""

    # =========================================================================
    # 19. EDITION REGION & BOUTIQUE LABEL (箭影 / 碟影 / 港台日美英德法欧韩 / 全区)
    # =========================================================================
    if bid in ("reg-arrow", "reg-diskino"):
        t1, t2 = ("ARROW", "箭影") if bid == "reg-arrow" else ("DISKINO", "碟影")
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <span class="f-serif" style="font-size:52px;font-weight:900;background:linear-gradient(180deg,#FFF7D1,{accent},{accent2});-webkit-background-clip:text;-webkit-text-fill-color:transparent;letter-spacing:0.08em;line-height:0.95;">{t1}</span>
            <span class="f-cjk-serif" style="background:linear-gradient(135deg,{accent},{accent2});color:#0A0C12;font-size:32px;font-weight:900;padding:6px 11px;border-radius:8px;line-height:1;">{t2}</span>
          </div>
        </div>"""

    if grp == "greg":
        lbl = html_lib.escape(badge["label"])
        sub = html_lib.escape(badge.get("sub", ""))
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:9px;">
            <span class="f-cjk-serif" style="font-size:50px;font-weight:900;color:#FFFFFF;letter-spacing:0.06em;line-height:1;">{lbl}</span>
            <span class="f-wide" style="background:linear-gradient(135deg,{accent},{accent2});color:#080B12;font-size:28px;padding:6px 11px;border-radius:8px;line-height:1;letter-spacing:0.06em;">{sub}</span>
          </div>
        </div>"""

    # =========================================================================
    # 20. ENHANCEMENT & STATUS (DIY / 臻彩 / AI修复 / 高码率 / 纯净版 / 完结 / 热更)
    # =========================================================================
    if grp == "gqual":
        lbl = html_lib.escape(badge["label"])
        sub = html_lib.escape(badge.get("sub", ""))
        is_cjk = any("\u4e00" <= ch <= "\u9fff" for ch in badge["label"])
        cls = "f-cjk" if is_cjk else "f-wide"
        fs = "48px" if is_cjk else "58px"
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <svg width="36" height="36" viewBox="0 0 24 24" fill="none">
              <path d="M12 2L14.5 9.5L22 12L14.5 14.5L12 22L9.5 14.5L2 12L9.5 9.5L12 2Z" fill="{accent}"/>
            </svg>
            <span class="{cls}" style="font-size:{fs};font-weight:900;background:linear-gradient(90deg,#FFFFFF 0%,{accent} 60%,{accent2} 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;line-height:1;letter-spacing:0.04em;">{lbl}</span>
            <span class="f-din" style="font-size:22px;font-weight:800;border:2.5px solid {accent};color:{accent};padding:3px 9px;border-radius:7px;line-height:1;letter-spacing:0.08em;">{sub}</span>
          </div>
        </div>"""

    # =========================================================================
    # 21. RELEASE / ENCODE GROUPS (56 — Sculpted Metallic Crest Wordmarks)
    # =========================================================================
    if grp == "grg":
        lbl = html_lib.escape(badge["label"])
        sub = html_lib.escape(badge.get("sub", "PT"))
        fs = "56px" if len(badge["label"]) <= 6 else ("48px" if len(badge["label"]) <= 9 else "42px")
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:10px;">
            <span style="width:10px;height:54px;border-radius:5px;background:linear-gradient(180deg,{accent},{accent2});"></span>
            <div style="display:flex;flex-direction:column;line-height:0.9;">
              <span class="f-wide" style="font-size:{fs};background:linear-gradient(180deg,#FFFFFF 20%,{accent} 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;letter-spacing:0.02em;">{lbl}</span>
              <span class="f-din" style="font-size:17px;font-weight:800;letter-spacing:0.24em;color:{accent2};margin-top:4px;">{sub} RELEASE</span>
            </div>
          </div>
        </div>"""

    # =========================================================================
    # 22. FANSUB GROUPS (28 — Calligraphic / Clean Subber Emblems)
    # =========================================================================
    if grp == "gfan":
        lbl = html_lib.escape(badge["label"])
        sub = html_lib.escape(badge.get("sub", "SUB"))
        is_cjk = any("\u4e00" <= ch <= "\u9fff" for ch in badge["label"])
        cls = "f-cjk" if is_cjk else "f-wide"
        fs = "46px" if is_cjk else "50px"
        return f"""<div class="wrap" id="badge">
          <div style="display:inline-flex;align-items:center;gap:9px;">
            <span class="f-wide" style="background:linear-gradient(135deg,{accent},{accent2});color:#080B12;font-size:24px;padding:5px 10px;border-radius:8px;line-height:1;">{sub}</span>
            <span class="{cls}" style="font-size:{fs};font-weight:900;color:#FFFFFF;line-height:1;letter-spacing:0.04em;">{lbl}</span>
          </div>
        </div>"""


def tight_normalize_png(png_path: Path, target_h: int = TARGET_H, pad_y: int = 4, pad_x: int = 6) -> int:
    im = Image.open(png_path).convert("RGBA")
    alpha = im.split()[3]
    mask = alpha.point(lambda a: 255 if a > 18 else 0)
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


def render_signature_pack(only_group: str = None):
    png_dir = ROOT / "assets" / "png" / "signature-art"
    png_dir.mkdir(parents=True, exist_ok=True)
    if not only_group:
        valid_ids = {b["id"] for b in BADGES}
        for old in png_dir.glob("*.png"):
            if old.stem not in valid_ids:
                old.unlink()

    dim_path = ROOT / "assets" / "dimensions.json"
    dims = json.loads(dim_path.read_text(encoding="utf-8")) if dim_path.exists() else {}
    widths = dims.get("signature-art", {}) if only_group else {}
    targets = [b for b in BADGES if (not only_group or b["group"] == only_group)]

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

        for b in targets:
            snippet = render_signature_html(b)
            page.evaluate("(html) => { document.getElementById('mount').innerHTML = html; }", snippet)
            el = page.locator("#badge")
            out_path = png_dir / f"{b['id']}.png"
            el.screenshot(path=str(out_path), omit_background=True)
            widths[b["id"]] = tight_normalize_png(out_path)

        browser.close()

    dims["signature-art"] = widths
    dim_path.write_text(json.dumps(dims, indent=2), encoding="utf-8")
    print(f"Done signature-art: {len(targets)} full-bleed 128px sculptural PNG badges!")


if __name__ == "__main__":
    import sys
    grp = sys.argv[2] if len(sys.argv) >= 3 and sys.argv[1] == "--group" else None
    render_signature_pack(grp)
