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
STYLES = [
    ("signature-art",  "Signature", "sig6"),
    ("mirror-surface", "Mirror",    "mir9"),
    ("hk-retro",       "Retro",     "ret11"),
    ("vertigo-neon",   "Vertigo",   "vrt6"),
    ("monster-comic",  "Monster",   "mon8"),
    ("cinema-glass",   "Glass",     "gls6"),
    ("floating-logo",  "Floating",  "flt6"),
    ("studio-pro",     "Simple",    "smp6"),
    ("pixel-retro",    "Pixel",     "pxl6"),
]


def make_image_url(repo: str, branch: str, cdn: str, fmt: str, style: str, badge_id: str, asset_ref: str = "be5bc4e") -> str:
    rel = f"assets/{fmt}/{style}/{badge_id}.{fmt}"
    ref = asset_ref or branch
    if cdn == "jsdelivr":
        return f"https://cdn.jsdelivr.net/gh/{repo}@{ref}/{rel}"
    return f"https://raw.githubusercontent.com/{repo}/{ref}/{rel}"


def build_payload(repo: str, branch: str, cdn: str, fmt: str, style: str, id_prefix: str, nuvio_groups: list, asset_ref: str = "be5bc4e") -> dict:
    filters = []
    for b in BADGES:
        filters.append({
            "id": f"{id_prefix}-{b['id']}",
            "groupId": b["group"],
            "name": b["name"],
            "pattern": b["pattern"],
            "imageURL": make_image_url(repo, branch, cdn, fmt, style, b["id"], asset_ref=asset_ref),
            "tagColor": "#00000000",
            "borderColor": "#00000000",
            "textColor": "#FFFFFF",
            "tagStyle": "filled",
            "isEnabled": True,
            "type": "filter",
        })
    return {"filters": filters, "groups": nuvio_groups}


def generate_jsons(repo: str, branch: str, asset_ref: str = "be5bc4e"):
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

    # Clean short-name directories (root + cdn/) AND legacy presets/ for compatibility
    presets_dir = ROOT / "presets"
    cdn_dir = ROOT / "cdn"
    cdn_dir.mkdir(parents=True, exist_ok=True)
    for sub in ("raw", "cdn", "svg", "cdn-svg"):
        (presets_dir / sub).mkdir(parents=True, exist_ok=True)
    for stale in presets_dir.glob("*.json"):
        stale.unlink()

    count = 0
    for style, short_name, id_prefix in STYLES:
        # 1. Default PNG (GitHub Raw) -> root short name (e.g. Simple.json) + legacy badges-*.json
        raw_png = json.dumps(build_payload(repo, branch, "raw", "png", style, id_prefix, nuvio_groups, asset_ref=asset_ref), ensure_ascii=False, indent=2)
        (ROOT / f"{short_name}.json").write_text(raw_png, encoding="utf-8")
        (ROOT / f"badges-{style}.json").write_text(raw_png, encoding="utf-8")
        (presets_dir / "raw" / f"badges-{style}.json").write_text(raw_png, encoding="utf-8")
        count += 1

        # 2. CDN PNG (jsDelivr) -> cdn/{short_name}.json + presets/cdn/badges-*.json
        cdn_png = json.dumps(build_payload(repo, branch, "jsdelivr", "png", style, id_prefix, nuvio_groups, asset_ref=asset_ref), ensure_ascii=False, indent=2)
        (cdn_dir / f"{short_name}.json").write_text(cdn_png, encoding="utf-8")
        (presets_dir / "cdn" / f"badges-{style}.json").write_text(cdn_png, encoding="utf-8")
        count += 1

        # 3 & 4. SVG presets (only for styles that have SVG directory)
        if (ROOT / "assets" / "svg" / style).exists():
            raw_svg = json.dumps(build_payload(repo, branch, "raw", "svg", style, f"{id_prefix}s", nuvio_groups, asset_ref=asset_ref), ensure_ascii=False, indent=2)
            (presets_dir / "svg" / f"badges-{style}.json").write_text(raw_svg, encoding="utf-8")
            count += 1

            cdn_svg = json.dumps(build_payload(repo, branch, "jsdelivr", "svg", style, f"{id_prefix}s", nuvio_groups, asset_ref=asset_ref), ensure_ascii=False, indent=2)
            (presets_dir / "cdn-svg" / f"badges-{style}.json").write_text(cdn_svg, encoding="utf-8")
            count += 1

    print(f"Generated {count} JSON presets (9 themes: Signature/Mirror/Retro/Vertigo/Monster/Glass/Floating/Simple/Pixel) for '{repo}@{branch}' (asset_ref={asset_ref}).")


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
        assert "(?<" not in b["pattern"], f"Lookbehind found in {b['id']}: {b['pattern']}"
        assert r"\+\b" not in b["pattern"], f"Broken +\\b found in {b['id']}: {b['pattern']}"

    cases = [
        (
            "Dune.Part.Two.2024.2160p.UHD.BluRay.REMUX.DV.P7.FEL.HDR10+.HEVC.10bit.TrueHD.7.1.Atmos.IMAX.国语.特效字幕-FraMeSToR",
            {"res-4k", "src-uhd-remux", "vis-dv-hdr10p", "dv-p7-fel", "vc-hevc", "bd-10bit", "aud-atmos-thd", "ch-71", "ed-imax", "lang-zh", "sub-fx", "rg-framestor"},
        ),
        (
            "Oppenheimer.2023.IMAX.Enhanced.2160p.DSNP.WEB-DL.DDP5.1.Atmos.DV.P5.H.265.24fps-FLUX",
            {"res-4k", "src-web-dl", "vis-dv", "dv-p5", "vc-hevc", "aud-atmos-ddp", "ch-51", "fps-24", "ed-imax-e", "sp-disney", "rg-flux"},
        ),
        (
            "The.Lord.of.the.Rings.Extended.2160p.UHD.BluRay.BDMV.原盘.DTS-HD.MA.7.1.DV.HDR10.国粤双语.双语字幕",
            {"res-4k", "src-uhd-bdmv", "vis-dv-hdr10", "aud-dtshd-ma", "ch-71", "ed-extended", "lang-mc", "sub-bilingual"},
        ),
        (
            "Interstellar.2014.1080p.BluRay.REMUX.AVC.DTS-HD.MA.5.1.Open.Matte.CHS-EPSiLON",
            {"res-1080p", "src-remux", "vc-avc", "aud-dtshd-ma", "ch-51", "ed-openmatte", "sub-zh", "rg-epsilon"},
        ),
        (
            "Severance.S02E01.2160p.ATVP.WEB-DL.DDP5.1.Atmos.DV.P8.1.HDR10+.AV1.10bit-NTb",
            {"res-4k", "src-web-dl", "vis-dv-hdr10p", "dv-p81", "vc-av1", "bd-10bit", "aud-atmos-ddp", "ch-51", "sp-apple", "rg-ntb"},
        ),
        (
            "Stranger.Things.S04.2160p.NF.WEB-DL.HDR10.H265.DDP5.1.Atmos.Multi-FLUX",
            {"res-4k", "src-web-dl", "vis-hdr10", "vc-hevc", "aud-atmos-ddp", "ch-51", "sp-netflix", "lang-multi", "rg-flux"},
        ),
        (
            "Gemini.Man.2019.2160p.UHD.BluRay.60fps.HFR.DV.HDR10.TrueHD.7.1.Atmos.HEVC",
            {"res-4k", "src-uhd-bluray", "vis-dv-hdr10", "vc-hevc", "aud-atmos-thd", "ch-71", "fps-60"},
        ),
        (
            "Spirited.Away.2001.1080p.BluRay.FLAC.5.1.10bit.x265.JPN.中文字幕-VCB-Studio",
            {"res-1080p", "src-bluray", "vc-hevc", "bd-10bit", "aud-flac", "ch-51", "lang-ja", "sub-zh", "rg-vcb"},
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
        # Grand Slam new format tests
        (
            "Blade.Runner.2049.2160p.UHD.BDMV.BD100.BT.2020.DV.P7.MEL.HDR10+.Auro-3D.9.1.6.HEVC.12bit.上译.简英双语",
            {"res-4k", "src-uhd-bdmv", "disc-bd100", "cs-bt2020", "vis-dv-hdr10p", "dv-p7-mel", "aud-auro3d", "ch-916", "vc-hevc", "bd-12bit", "lang-shangyi", "sub-chs-eng"},
        ),
        (
            "Spider-Man.2023.2160p.BCORE.WEB-DL.IMAX.Enhanced.DTS-X.Master.Audio.7.1.2.DCI-P3.VVC.10bit.官译",
            {"res-4k", "src-web-dl", "sp-bcore", "ed-imax-e", "aud-dtsx-ma", "ch-712", "cs-dcip3", "vc-vvc", "bd-10bit", "sub-official"},
        ),
        (
            "Mad.Max.Fury.Road.Black.and.White.2160p.BluRay.BD66.HDR10.ALAC.5.1.4.4:4:4.FRA.简繁内封",
            {"res-4k", "src-uhd-bluray", "disc-bd66", "vis-hdr10", "aud-alac", "ch-514", "cs-444", "lang-fr", "sub-chs-cht", "subm-soft", "ed-bw"},
        ),
        (
            "Pulp.Fiction.1994.35mm.Scan.1080p.BluRay.DTS-HD.MA.5.1.AVC.ENG",
            {"res-1080p", "src-bluray", "ed-film", "aud-dtshd-ma", "ch-51", "vc-avc", "lang-en"},
        ),
        (
            "狂飙.2023.4K.UHDTV.CCTV4K.HDR.Vivid.HE-AAC.5.1.60fps.公映国语.RAW",
            {"res-4k", "src-uhdtv", "sp-cctv", "vis-hdr-vivid", "aud-heaac", "ch-51", "fps-60", "lang-theatrical-zh", "sub-raw"},
        ),
        (
            "Evangelion.1080p.SeaDex.BD50.BluRay.FLAC.2.0.10bit.HEVC.JPN.无字幕",
            {"res-1080p", "src-bluray", "disc-bd50", "ed-seadex", "aud-flac", "ch-20", "bd-10bit", "vc-hevc", "lang-ja", "sub-raw"},
        ),
        (
            "Star.Wars.1977.480p.LaserDisc.LPCM.2.0.MPEG-2.ENG",
            {"res-480p", "src-laserdisc", "aud-lpcm", "ch-20", "vc-mpeg2", "lang-en"},
        ),
        (
            "庆余年.2024.2160p.WeTV.WEB-DL.HDR10+.Adaptive.Dolby.AC-4.5.1.H265.台配.繁英双语",
            {"res-4k", "src-web-dl", "sp-wetv", "vis-hdr10p-adapt", "aud-ac4", "ch-51", "vc-hevc", "lang-tw", "sub-cht-eng"},
        ),
        # Multiline Title + MediaInfo / Emby MediaStream tests
        (
            "绝命毒师 - S01E01 - 第 1 集\n1920x1080 SDR MP4 h264 aac 2.0 24.0 fps",
            {"res-1080p", "vis-sdr", "vc-avc", "ctn-mp4", "aud-aac", "ch-20", "fps-24"},
        ),
        (
            "教父 (1972) - 2160p\n3840x2160 DOVIWithHDR10 hevc truehd 7.1 Atmos 23.976025 fps",
            {"res-4k", "vis-dv-hdr10", "vc-hevc", "aud-atmos-thd", "ch-71", "fps-24"},
        ),
        (
            "片名\n3840x2160 DOVIWithHDR10Plus av1 pcm_s24le 5.1 59.94006 fps",
            {"res-4k", "vis-dv-hdr10p", "vc-av1", "aud-lpcm", "ch-51", "fps-60"},
        ),
        # Real WWPlayer screenshot & CinemaScope / Container / Deadlock / + boundary tests
        (
            "嗜血法医：杀魔复生 - S02E08 - 第 8 集 - 2160p - WEB-DL HDR DoVi.mkv",
            {"res-4k", "src-web-dl", "vis-dv-hdr10", "ctn-mkv"},
        ),
        (
            "嗜血法医：杀魔复生 - S02E08 - 第 8 集 - WEB-DL HDR DoVi.mkv\n3840x1920 2K 24 fps",
            {"res-4k", "src-web-dl", "vis-dv-hdr10", "ctn-mkv", "fps-24"},
        ),
        (
            "嗜血法医：杀魔复生 - S02E08 - 第 8 集 - WEB-DL HDR DoVi.mkv\n2K",
            {"res-2k", "src-web-dl", "vis-dv-hdr10", "ctn-mkv"},
        ),
        (
            "Movie.2026.1920x800.Dolby.Digital+.Disney+.mkv",
            {"res-1080p", "aud-ddp", "sp-disney", "ctn-mkv"},
        ),
        (
            "Movie.2026.3840x1600.DOVIWithHLG.HLG.Apple.TV+.m2ts",
            {"res-4k", "vis-dv", "sp-apple", "ctn-m2ts"},
        ),
        (
            "Movie.2026.2160p.1080p.HDR.10+.Paramount+.Dolby.Digital+.Atmos.mkv",
            {"res-4k", "vis-hdr10p", "sp-paramount", "aud-atmos-ddp", "ctn-mkv"},
        ),
        (
            "Movie.2026.2560x1080.HDTS.mp4",
            {"res-2k", "src-ts", "ctn-mp4"},
        ),
        (
            "CCTV4K.2026.2160p.mpeg2video.aac_latm.ts",
            {"res-4k", "sp-cctv", "vc-mpeg2", "aud-aac", "ctn-ts"},
        ),
        (
            "CloudMovie.2026.1280x534.SDR.strm",
            {"res-720p", "vis-sdr", "ctn-strm"},
        ),
        ("SDR", {"vis-sdr"}),
        ("MKV", {"ctn-mkv"}),
        ("MP4", {"ctn-mp4"}),
        ("2K", {"res-2k"}),
        # ViuTV & Decoupled FX vs Subtitle Format (ASS / PGS / SRT / VOBSUB) tests
        (
            "IT.Dog.S01.2022.1080p.ViuTV.WEB-DL.H264.AAC.粤语.繁英双语.SRT.mkv",
            {"res-1080p", "src-web-dl", "sp-viutv", "vc-avc", "ctn-mkv", "aud-aac", "lang-yue", "sub-cht-eng", "sfmt-srt"},
        ),
        (
            "Oppenheimer.2023.2160p.BluRay.DIY.特效字幕.SUP.mkv",
            {"res-4k", "src-uhd-bluray", "ctn-mkv", "sub-fx", "sfmt-pgs", "qual-diy"},
        ),
        (
            "Frieren.S01E01.1080p.WEB-DL.官译中字.ASS.mkv",
            {"res-1080p", "src-web-dl", "ctn-mkv", "sub-official", "sfmt-ass"},
        ),
        (
            "Suzume.2022.1080p.BluRay.特效双语.ASS.mkv",
            {"res-1080p", "src-bluray", "ctn-mkv", "sub-fx", "sfmt-ass"},
        ),
        (
            "Kick-Ass.2010.1080p.BluRay.x264.中文字幕.SRT.mkv",
            {"res-1080p", "src-bluray", "vc-avc", "ctn-mkv", "sub-zh", "sfmt-srt"},
        ),
        # 22-Group Grand Slam Expansion: Release Groups, Fansubs, Regions, Mounts, Anti-False-Positives
        (
            "The.Princess.and.the.Frog.2009.1080p.BluRay.x264.DTS-WiKi.mkv",
            {"res-1080p", "src-bluray", "vc-avc", "aud-dts", "ctn-mkv", "rg-wiki"},
        ),
        (
            "Decibel.2022.2160p.WEB-DL.HEVC.AAC.KOR.SDH-HHWEB.mkv",
            {"res-4k", "src-web-dl", "vc-hevc", "aud-aac", "lang-ko", "subm-sdh", "rg-hhweb", "ctn-mkv"},
        ),
        (
            "El.Caso.Asunta.S01E01.1080p.NF.WEB-DL.DDP5.1.H264.ESP.mkv",
            {"res-1080p", "src-web-dl", "sp-netflix", "aud-ddp", "ch-51", "vc-avc", "lang-es", "ctn-mkv"},
        ),
        (
            "无间道.Infernal.Affairs.2002.港版.箭影.2160p.UHD.BluRay.DIY.国粤双语.内封特效.ASS@FRDS.mkv",
            {"res-4k", "src-uhd-bluray", "reg-arrow", "qual-diy", "lang-mc", "sub-fx", "subm-soft", "sfmt-ass", "rg-frds", "ctn-mkv"},
        ),
        (
            "[桜都字幕组][葬送的芙莉莲][01][1080p][巴哈姆特][HEVC][10bit][简繁内封][ASS]-VCB-Studio.mkv",
            {"res-1080p", "sp-bahamut", "vc-hevc", "bd-10bit", "sub-chs-cht", "subm-soft", "sfmt-ass", "rg-vcb", "fan-sakurato", "ctn-mkv"},
        ),
        (
            "新闻女王.2023.4K.myTV.SUPER.臻彩.HEVC.粤语.全集完结-ADWeb.mp4",
            {"res-4k", "sp-mytv", "qual-zhencai", "vc-hevc", "lang-yue", "rg-adweb", "ctn-mp4"},
        ),
        (
            "[Erai-raws] Jujutsu Kaisen - 01 [1080p][WEB-DL][Multiple Subtitle].mkv",
            {"res-1080p", "src-web-dl", "fan-erai", "ctn-mkv"},
        ),
        (
            "罗马假日.1953.美版.1080p.BluRay.长译.YYeTs.外挂字幕.SRT-CMCT.mkv",
            {"res-1080p", "src-bluray", "reg-us", "lang-changyi", "fan-yyets", "subm-ext", "sfmt-srt", "rg-cmct", "ctn-mkv"},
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
    parser.add_argument("--asset-ref", default="be5bc4e", help="Immutable git commit ref for asset URLs")
    args = parser.parse_args()

    run_regex_tests()
    generate_jsons(args.repo, args.branch, asset_ref=args.asset_ref)
