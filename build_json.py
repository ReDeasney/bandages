"""
Generates Nuvio / Fusion compatible badges.json files for all 3 CineBadges themes
(both GitHub Raw and jsDelivr CDN, in PNG and SVG formats), and verifies every
regex pattern against realistic international & Chinese PT/NAS release titles.

Usage:
  python build_json.py --repo ReDeasney/bandages
"""

import argparse
import json
import re
from pathlib import Path
from catalog import GROUPS, BADGES

ROOT = Path(__file__).resolve().parent
STYLES = ["signature-art", "cinema-glass", "floating-logo", "studio-pro", "pixel-retro"]


def make_image_url(repo: str, branch: str, cdn: str, fmt: str, style: str, badge_id: str) -> str:
    rel = f"assets/{fmt}/{style}/{badge_id}.{fmt}"
    if cdn == "jsdelivr":
        return f"https://cdn.jsdelivr.net/gh/{repo}@{branch}/{rel}"
    return f"https://raw.githubusercontent.com/{repo}/refs/heads/{branch}/{rel}"


def build_payload(repo: str, branch: str, cdn: str, fmt: str, style: str, nuvio_groups: list) -> dict:
    filters = []
    for b in BADGES:
        filters.append({
            "id": b["id"],
            "groupId": b["group"],
            "name": b["name"],
            "pattern": b["pattern"],
            "imageURL": make_image_url(repo, branch, cdn, fmt, style, b["id"]),
            "tagColor": "#00000000",
            "borderColor": "#00000000",
            "textColor": "#FFFFFF",
            "tagStyle": "filled",
            "isEnabled": True,
            "type": "filter",
        })
    return {"filters": filters, "groups": nuvio_groups}


def generate_jsons(repo: str, branch: str):
    nuvio_groups = [
        {
            "id": g["id"],
            "name": g["name"],
            "color": g["color"],
            "borderColor": g["borderColor"],
            "isExpanded": g["isExpanded"],
        }
        for g in GROUPS
    ]

    # Clean old presets folder files before regenerating
    presets_dir = ROOT / "presets"
    for sub in ("raw", "cdn", "svg", "cdn-svg"):
        (presets_dir / sub).mkdir(parents=True, exist_ok=True)
    for stale in presets_dir.glob("*.json"):
        stale.unlink()

    count = 0
    for style in STYLES:
        # 1. Default PNG (GitHub Raw) -> root + presets/raw/
        raw_png = json.dumps(build_payload(repo, branch, "raw", "png", style, nuvio_groups), ensure_ascii=False, indent=2)
        (ROOT / f"badges-{style}.json").write_text(raw_png, encoding="utf-8")
        (presets_dir / "raw" / f"badges-{style}.json").write_text(raw_png, encoding="utf-8")
        count += 1

        # 2. CDN PNG (jsDelivr) -> presets/cdn/
        cdn_png = json.dumps(build_payload(repo, branch, "jsdelivr", "png", style, nuvio_groups), ensure_ascii=False, indent=2)
        (presets_dir / "cdn" / f"badges-{style}.json").write_text(cdn_png, encoding="utf-8")
        count += 1

        # 3 & 4. SVG presets (only for styles that have SVG directory)
        if (ROOT / "assets" / "svg" / style).exists():
            raw_svg = json.dumps(build_payload(repo, branch, "raw", "svg", style, nuvio_groups), ensure_ascii=False, indent=2)
            (presets_dir / "svg" / f"badges-{style}.json").write_text(raw_svg, encoding="utf-8")
            count += 1

            cdn_svg = json.dumps(build_payload(repo, branch, "jsdelivr", "svg", style, nuvio_groups), ensure_ascii=False, indent=2)
            (presets_dir / "cdn-svg" / f"badges-{style}.json").write_text(cdn_svg, encoding="utf-8")
            count += 1

    print(f"Generated {count} JSON presets (Raw PNG, jsDelivr PNG, Raw SVG, jsDelivr SVG for all 3 styles) for '{repo}@{branch}'.")


def simulate_nuvio_match(title: str):
    """Simulates Nuvio's group-exclusive first-match-wins badge evaluation."""
    matched = []
    seen_groups = set()
    for b in BADGES:
        if b["group"] in seen_groups:
            continue
        if re.search(b["pattern"], title):
            matched.append(b["id"])
            seen_groups.add(b["group"])
    return matched


def simulate_independent_match(title: str):
    """Simulates players that run ALL filters independently without groupId exclusivity."""
    return [b["id"] for b in BADGES if re.search(b["pattern"], title)]


def run_regex_tests():
    for b in BADGES:
        re.compile(b["pattern"])

    cases = [
        (
            "Dune.Part.Two.2024.2160p.UHD.BluRay.REMUX.DV.P7.FEL.HDR10+.HEVC.10bit.TrueHD.7.1.Atmos.IMAX.国语.特效字幕-FraMeSToR",
            {"res-4k", "src-uhd-remux", "vis-dv-hdr10p", "dv-p7-fel", "vc-hevc", "bd-10bit", "aud-atmos-thd", "ch-71", "ed-imax", "lang-zh", "sub-ass"},
        ),
        (
            "Oppenheimer.2023.IMAX.Enhanced.2160p.DSNP.WEB-DL.DDP5.1.Atmos.DV.P5.H.265.24fps-FLUX",
            {"res-4k", "src-web-dl", "vis-dv", "dv-p5", "vc-hevc", "aud-atmos-ddp", "ch-51", "fps-24", "ed-imax-e", "sp-disney"},
        ),
        (
            "The.Lord.of.the.Rings.Extended.2160p.UHD.BluRay.BDMV.原盘.DTS-HD.MA.7.1.DV.HDR10.国粤双语.双语字幕",
            {"res-4k", "src-uhd-bdmv", "vis-dv-hdr10", "aud-dtshd-ma", "ch-71", "ed-extended", "lang-mc", "sub-bilingual"},
        ),
        (
            "Interstellar.2014.1080p.BluRay.REMUX.AVC.DTS-HD.MA.5.1.Open.Matte.CHS-EPSiLON",
            {"res-1080p", "src-remux", "vc-avc", "aud-dtshd-ma", "ch-51", "ed-openmatte", "sub-zh"},
        ),
        (
            "Severance.S02E01.2160p.ATVP.WEB-DL.DDP5.1.Atmos.DV.P8.1.HDR10+.AV1.10bit-NTb",
            {"res-4k", "src-web-dl", "vis-dv-hdr10p", "dv-p8", "vc-av1", "bd-10bit", "aud-atmos-ddp", "ch-51", "sp-apple"},
        ),
        (
            "Stranger.Things.S04.2160p.NF.WEB-DL.HDR10.H265.DDP5.1.Atmos.Multi-FLUX",
            {"res-4k", "src-web-dl", "vis-hdr10", "vc-hevc", "aud-atmos-ddp", "ch-51", "sp-netflix", "lang-multi"},
        ),
        (
            "Gemini.Man.2019.2160p.UHD.BluRay.60fps.HFR.DV.HDR10.TrueHD.7.1.Atmos.HEVC",
            {"res-4k", "src-uhd-bluray", "vis-dv-hdr10", "vc-hevc", "aud-atmos-thd", "ch-71", "fps-60"},
        ),
        (
            "Spirited.Away.2001.1080p.BluRay.FLAC.5.1.10bit.x265.JPN.中文字幕-VCB-Studio",
            {"res-1080p", "src-bluray", "vc-hevc", "bd-10bit", "aud-flac", "ch-51", "lang-ja", "sub-zh"},
        ),
        (
            "三体.2023.4K.60fps.HDR.Vivid.Audio.Vivid.Bilibili.HEVC.10bit.国语",
            {"res-4k", "vis-hdr-vivid", "vc-hevc", "bd-10bit", "aud-vivid", "fps-60", "sp-bilibili", "lang-zh"},
        ),
        (
            "Avatar.The.Way.of.Water.2022.1080p.BluRay.3D.DTS-X.7.1.4.H264",
            {"res-1080p", "src-bluray", "vis-3d", "vc-avc", "aud-dtsx", "ch-714"},
        ),
        (
            "Seven.Samurai.1954.Criterion.1080p.BluRay.Remastered.LPCM.1.0.AVC-SiCFoI",
            {"res-1080p", "src-bluray", "vc-avc", "aud-lpcm", "ch-10", "ed-criterion"},
        ),
        (
            "New.Movie.2026.720p.HDCAM.MP3.2.0.XviD",
            {"res-720p", "src-cam", "vc-xvid", "aud-mp3", "ch-20"},
        ),
        (
            "BBC.Planet.Earth.III.2160p.HDTV.HLG.50fps.HEVC.10bit.AAC.2.0.ENG",
            {"res-4k", "src-hdtv", "vis-hlg", "vc-hevc", "bd-10bit", "aud-aac", "ch-20", "fps-50", "lang-en"},
        ),
    ]

    failures = 0
    for title, expected in cases:
        got_grp = set(simulate_nuvio_match(title))
        got_ind = set(simulate_independent_match(title))
        if got_grp != expected or got_ind != expected:
            print(f"[FAIL] {title}")
            if got_grp != expected:
                print(f"  Grouped     missing={sorted(expected - got_grp)} extra={sorted(got_grp - expected)}")
            if got_ind != expected:
                print(f"  Independent missing={sorted(expected - got_ind)} extra={sorted(got_ind - expected)}")
            failures += 1
        else:
            print(f"[PASS] {len(got_ind):2d} badges (both grouped & independent) -> {title[:62]}")

    assert failures == 0, f"{failures} regex test(s) failed!"
    print(f"All {len(BADGES)} regexes compiled & all {len(cases)} tests PASSED in BOTH grouped & independent modes!")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate Nuvio badge JSON presets.")
    parser.add_argument("--repo", default="ReDeasney/bandages", help="GitHub repo (owner/name)")
    parser.add_argument("--branch", default="main", help="Git branch name")
    args = parser.parse_args()

    run_regex_tests()
    generate_jsons(args.repo, args.branch)
