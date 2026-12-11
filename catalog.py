"""
CineBadges — Flagship 108-Badge Catalog & Regex Engine for Nuvio / Fusion
Covers 13 mutually-exclusive groups with battle-tested regexes for both
international scene/P2P releases and Chinese PT/NAS naming conventions.
"""

GROUPS = [
    {"id": "gr",   "name": "Resolution",        "name_zh": "分辨率",     "color": "#FFF5C451", "borderColor": "#00000000", "isExpanded": True},
    {"id": "gs",   "name": "Source",            "name_zh": "片源封装",   "color": "#FF38BDF8", "borderColor": "#00000000", "isExpanded": True},
    {"id": "gv",   "name": "Dynamic Range",     "name_zh": "动态范围",   "color": "#FFC084FC", "borderColor": "#00000000", "isExpanded": True},
    {"id": "gdv",  "name": "Dolby Vision Profile", "name_zh": "杜比视界规格", "color": "#FFA78BFA", "borderColor": "#00000000", "isExpanded": True},
    {"id": "gvc",  "name": "Video Codec",       "name_zh": "视频编码",   "color": "#FF34D399", "borderColor": "#00000000", "isExpanded": True},
    {"id": "gbd",  "name": "Bit Depth",         "name_zh": "色深",       "color": "#FF67E8F9", "borderColor": "#00000000", "isExpanded": True},
    {"id": "ga",   "name": "Audio Codec",       "name_zh": "音频格式",   "color": "#FF818CF8", "borderColor": "#00000000", "isExpanded": True},
    {"id": "gc",   "name": "Audio Channels",    "name_zh": "声道布局",   "color": "#FFE2C07D", "borderColor": "#00000000", "isExpanded": True},
    {"id": "gfps", "name": "Frame Rate",        "name_zh": "帧率",       "color": "#FF38BDF8", "borderColor": "#00000000", "isExpanded": True},
    {"id": "ged",  "name": "Edition & IMAX",    "name_zh": "特供版本",   "color": "#FFFBBF24", "borderColor": "#00000000", "isExpanded": True},
    {"id": "gsp",  "name": "Streaming",         "name_zh": "流媒体平台", "color": "#FFF472B6", "borderColor": "#00000000", "isExpanded": True},
    {"id": "gla",  "name": "Audio Language",    "name_zh": "音轨语言",   "color": "#FF4ADE80", "borderColor": "#00000000", "isExpanded": True},
    {"id": "gsub", "name": "Subtitles",         "name_zh": "字幕规格",   "color": "#FFFDA4AF", "borderColor": "#00000000", "isExpanded": True},
]

# Each badge entry:
#   id: unique filter id & filename stem
#   group: groupId (order within same group = priority, first match wins)
#   name: display name in Nuvio settings
#   label: primary bold text on badge
#   sub: optional secondary tag / subtitle (used in split / stacked / dual-zone styles)
#   tag_left: short left-chamber label for Studio Pro style (or icon if None)
#   icon: custom vector glyph key
#   accent: primary hex color
#   accent2: secondary gradient hex color
#   tier: visual prominence ('gold' | 'prism' | 'accent' | 'silver' | 'warn')
#   pattern: regex pattern with (?i)
BADGES = [
    # =========================================================================
    # 1. RESOLUTION (8)
    # =========================================================================
    {
        "id": "res-8k", "group": "gr", "name": "8K Ultra HD",
        "label": "8K", "sub": "UHD", "tag_left": "8K", "icon": "res",
        "accent": "#F5C451", "accent2": "#F97316", "tier": "gold",
        "pattern": r"(?i)^(?=.*(?:\b4320[pi]?\b|\b8[\s._-]?k\b|\bfuhd\b|(?:7680|8192)[x×*]4320))(?!.*\b(?:2160[pi]?|1080[pi]?|720[pi]?|4k)\b)",
    },
    {
        "id": "res-4k", "group": "gr", "name": "4K Ultra HD",
        "label": "4K", "sub": "UHD", "tag_left": "4K", "icon": "res",
        "accent": "#F5C451", "accent2": "#FBBF24", "tier": "gold",
        "pattern": r"(?i)^(?=.*(?:\b2160[pi]?\b|\b4[\s._-]?k\b|\buhd\b|3840[x×*]2160))(?!.*\b(?:1080[pi]?|720[pi]?|480[pi]?)\b)",
    },
    {
        "id": "res-2k", "group": "gr", "name": "2K QHD",
        "label": "2K", "sub": "QHD", "tag_left": "2K", "icon": "res",
        "accent": "#38BDF8", "accent2": "#818CF8", "tier": "accent",
        "pattern": r"(?i)^(?=.*(?:\b1440[pi]?\b|\b2[\s._-]?k\b|\bqhd\b|2560[x×*]1440))(?!.*\b(?:2160[pi]?|4k|1080[pi]?)\b)",
    },
    {
        "id": "res-1080p", "group": "gr", "name": "1080p Full HD",
        "label": "1080p", "sub": "FHD", "tag_left": "FHD", "icon": "res",
        "accent": "#E2E8F0", "accent2": "#94A3B8", "tier": "silver",
        "pattern": r"(?i)(?:\b1080[pi]?\b|\bfhd\b|\bfull[\s._-]?hd\b|1920[x×*]1080)",
    },
    {
        "id": "res-720p", "group": "gr", "name": "720p HD",
        "label": "720p", "sub": "HD", "tag_left": "HD", "icon": "res",
        "accent": "#94A3B8", "accent2": "#64748B", "tier": "silver",
        "pattern": r"(?i)(?:\b720[pi]?\b|1280[x×*]720)",
    },
    {
        "id": "res-576p", "group": "gr", "name": "576p PAL",
        "label": "576p", "sub": "PAL", "tag_left": "PAL", "icon": "res",
        "accent": "#94A3B8", "accent2": "#64748B", "tier": "silver",
        "pattern": r"(?i)\b576[pi]?\b",
    },
    {
        "id": "res-480p", "group": "gr", "name": "480p SD",
        "label": "480p", "sub": "SD", "tag_left": "SD", "icon": "res",
        "accent": "#78716C", "accent2": "#57534E", "tier": "silver",
        "pattern": r"(?i)(?:\b480[pi]?\b|\bsdtv\b)",
    },
    {
        "id": "res-360p", "group": "gr", "name": "360p LD",
        "label": "360p", "sub": "LD", "tag_left": "LD", "icon": "res",
        "accent": "#78716C", "accent2": "#57534E", "tier": "silver",
        "pattern": r"(?i)\b(?:360|240)[pi]?\b",
    },

    # =========================================================================
    # 2. SOURCE & RELEASE (12)
    # =========================================================================
    {
        "id": "src-uhd-remux", "group": "gs", "name": "UHD REMUX",
        "label": "UHD REMUX", "sub": "MASTER", "tag_left": "UHD", "icon": "remux",
        "accent": "#38BDF8", "accent2": "#6366F1", "tier": "gold",
        "pattern": r"(?i)^(?=.*(?:\buhd\b|\b2160[pi]?\b|\b4k\b))(?=.*(?:\b|(?<=bd|hd))remux\b)",
    },
    {
        "id": "src-remux", "group": "gs", "name": "REMUX",
        "label": "REMUX", "sub": "LOSSLESS", "tag_left": "BD", "icon": "remux",
        "accent": "#38BDF8", "accent2": "#0EA5E9", "tier": "accent",
        "pattern": r"(?i)^(?!.*(?:\buhd\b|\b2160[pi]?\b|\b4k\b)).*(?:\b|(?<=bd|hd))remux\b",
    },
    {
        "id": "src-uhd-bdmv", "group": "gs", "name": "UHD BDMV 原盘",
        "label": "UHD BDMV", "sub": "原盘", "tag_left": "原盘", "icon": "disc",
        "accent": "#60A5FA", "accent2": "#A855F7", "tier": "gold",
        "pattern": r"(?i)^(?=.*(?:\buhd\b|\b2160[pi]?\b|\b4k\b))(?=.*(?:\bbdmv\b|\bcomplete[\s._-]?uhd\b|\buhd[\s._-]?iso\b|原盘))(?!.*remux\b)",
    },
    {
        "id": "src-bdmv", "group": "gs", "name": "BDMV 原盘",
        "label": "BDMV", "sub": "原盘", "tag_left": "原盘", "icon": "disc",
        "accent": "#60A5FA", "accent2": "#3B82F6", "tier": "accent",
        "pattern": r"(?i)^(?!.*(?:\buhd\b|\b2160[pi]?\b|\b4k\b|remux\b)).*(?:\bbdmv\b|\bbd[\s._-]?iso\b|\bcomplete[\s._-]?bluray\b|蓝光原盘|原盘)",
    },
    {
        "id": "src-uhd-bluray", "group": "gs", "name": "Ultra HD Blu-ray",
        "label": "UHD BLU-RAY", "sub": "", "tag_left": "UHD", "icon": "disc",
        "accent": "#3B82F6", "accent2": "#38BDF8", "tier": "accent",
        "pattern": r"(?i)^(?!.*(?:remux\b|\bbdmv\b|原盘))(?=(?:.*\b(?:uhd|ultra[\s._-]?hd)[\s._-]*(?:blu[\s._-]?ray|bluray|bd)\b|(?=.*(?:\b2160[pi]?\b|\b4k\b))(?=.*\b(?:blu[\s._-]?ray|bluray)\b)))",
    },
    {
        "id": "src-bluray", "group": "gs", "name": "Blu-ray",
        "label": "BLU-RAY", "sub": "", "tag_left": "DISC", "icon": "disc",
        "accent": "#38BDF8", "accent2": "#0284C7", "tier": "accent",
        "pattern": r"(?i)^(?!.*(?:\buhd\b|\bultra[\s._-]?hd\b|\b2160[pi]?\b|\b4k\b|remux\b|\bbdmv\b|原盘)).*\b(?:blu[\s._-]?ray|bluray|bd[\s._-]?rip|bdrip|brrip)\b",
    },
    {
        "id": "src-web-dl", "group": "gs", "name": "WEB-DL",
        "label": "WEB-DL", "sub": "", "tag_left": "WEB", "icon": "web",
        "accent": "#2DD4BF", "accent2": "#06B6D4", "tier": "accent",
        "pattern": r"(?i)\b(?:web[\s._-]?dl|webdl)\b",
    },
    {
        "id": "src-webrip", "group": "gs", "name": "WEBRip",
        "label": "WEBRIP", "sub": "", "tag_left": "WEB", "icon": "web",
        "accent": "#14B8A6", "accent2": "#0D9488", "tier": "accent",
        "pattern": r"(?i)\b(?:web[\s._-]?rip|webrip)\b",
    },
    {
        "id": "src-hdtv", "group": "gs", "name": "HDTV",
        "label": "HDTV", "sub": "", "tag_left": "TV", "icon": "tv",
        "accent": "#A3E635", "accent2": "#22C55E", "tier": "accent",
        "pattern": r"(?i)\b(?:hd[\s._-]?tv|hdtv|pdtv|dsr)\b",
    },
    {
        "id": "src-hdrip", "group": "gs", "name": "HDRip",
        "label": "HDRIP", "sub": "", "tag_left": "RIP", "icon": "web",
        "accent": "#FBBF24", "accent2": "#D97706", "tier": "accent",
        "pattern": r"(?i)\b(?:hd[\s._-]?rip|hdrip|hc[\s._-]?hdrip)\b",
    },
    {
        "id": "src-dvd", "group": "gs", "name": "DVD",
        "label": "DVD", "sub": "RIP", "tag_left": "DVD", "icon": "disc",
        "accent": "#CBD5E1", "accent2": "#94A3B8", "tier": "silver",
        "pattern": r"(?i)\b(?:dvd[\s._-]?rip|dvdrip|dvdr|dvd[59]|ntsc[\s._-]?dvd)\b",
    },
    {
        "id": "src-cam", "group": "gs", "name": "CAM / TS",
        "label": "CAM / TS", "sub": "LOW", "tag_left": "WARN", "icon": "warn",
        "accent": "#FB7185", "accent2": "#E11D48", "tier": "warn",
        "pattern": r"(?i)\b(?:hd[\s._-]?cam|cam[\s._-]?rip|cam|hd[\s._-]?ts|telesync|telecine|dvdscr|screener)\b",
    },

    # =========================================================================
    # 3. DYNAMIC RANGE & HDR (10)
    # =========================================================================
    {
        "id": "vis-dv-hdr10p", "group": "gv", "name": "Dolby Vision + HDR10+",
        "label": "DV · HDR10+", "sub": "HYBRID", "tag_left": "DV+", "icon": "dolby",
        "accent": "#C084FC", "accent2": "#FBBF24", "tier": "prism",
        "pattern": r"(?i)^(?=.*(?:\bdolby[\s._-]?vision\b|\bdovi\b|\bdbv\b|\bdv\b(?!d|[\s._-]?rip)|杜比视界))(?=.*(?:hdr[\s._-]?10[\s._-]*(?:\+|plus)))",
    },
    {
        "id": "vis-dv-hdr10", "group": "gv", "name": "Dolby Vision + HDR10",
        "label": "DV · HDR10", "sub": "HYBRID", "tag_left": "DV", "icon": "dolby",
        "accent": "#C084FC", "accent2": "#FB923C", "tier": "prism",
        "pattern": r"(?i)^(?=.*(?:\bdolby[\s._-]?vision\b|\bdovi\b|\bdbv\b|\bdv\b(?!d|[\s._-]?rip)|杜比视界))(?=.*\bhdr(?:10)?\b)(?!.*hdr[\s._-]?10[\s._-]*(?:\+|plus))",
    },
    {
        "id": "vis-dv", "group": "gv", "name": "Dolby Vision",
        "label": "DOLBY VISION", "sub": "", "tag_left": "DV", "icon": "dolby",
        "accent": "#C084FC", "accent2": "#818CF8", "tier": "prism",
        "pattern": r"(?i)^(?!.*\bhdr(?:10)?\b)(?!.*hdr[\s._-]?10[\s._-]*(?:\+|plus)).*(?:\bdolby[\s._-]?vision\b|\bdovi\b|\bdbv\b|\bdv\b(?![\s._-]*(?:rip|d))|杜比视界)",
    },
    {
        "id": "vis-hdr10p", "group": "gv", "name": "HDR10+",
        "label": "HDR10+", "sub": "", "tag_left": "HDR+", "icon": "prism",
        "accent": "#FB923C", "accent2": "#F43F5E", "tier": "prism",
        "pattern": r"(?i)^(?!.*(?:\bdolby[\s._-]?vision\b|\bdovi\b|\bdbv\b|\bdv\b(?![\s._-]*(?:rip|d))|杜比视界)).*(?:\bhdr[\s._-]?10[\s._-]*(?:\+|plus)\b|hdr10\+)",
    },
    {
        "id": "vis-hdr-vivid", "group": "gv", "name": "HDR Vivid 菁彩HDR",
        "label": "HDR VIVID", "sub": "菁彩", "tag_left": "VIVID", "icon": "prism",
        "accent": "#F472B6", "accent2": "#FBBF24", "tier": "prism",
        "pattern": r"(?i)^(?!.*(?:\bdolby[\s._-]?vision\b|\bdovi\b|\bdbv\b|\bdv\b(?![\s._-]*(?:rip|d))|杜比视界)).*(?:\bhdr[\s._-]?vivid\b|\bcuva[\s._-]?hdr\b|菁彩[\s._-]?hdr|菁彩视界)",
    },
    {
        "id": "vis-hdr10", "group": "gv", "name": "HDR10",
        "label": "HDR10", "sub": "", "tag_left": "HDR", "icon": "prism",
        "accent": "#F59E0B", "accent2": "#F97316", "tier": "accent",
        "pattern": r"(?i)^(?!.*(?:\bdolby[\s._-]?vision\b|\bdovi\b|\bdbv\b|\bdv\b(?![\s._-]*(?:rip|d))|杜比视界|hdr[\s._-]?10[\s._-]*(?:\+|plus)|\bhdr[\s._-]?vivid\b|菁彩)).*\bhdr[\s._-]?10\b(?![\s._-]*(?:\+|plus))",
    },
    {
        "id": "vis-hlg", "group": "gv", "name": "HLG HDR",
        "label": "HLG", "sub": "HDR", "tag_left": "HLG", "icon": "prism",
        "accent": "#34D399", "accent2": "#38BDF8", "tier": "accent",
        "pattern": r"(?i)^(?!.*(?:\bdolby[\s._-]?vision\b|\bdovi\b|\bdv\b(?![\s._-]*(?:rip|d))|\bhdr[\s._-]?10|\bhdr[\s._-]?vivid\b)).*\bhlg\b",
    },
    {
        "id": "vis-hdr", "group": "gv", "name": "HDR",
        "label": "HDR", "sub": "", "tag_left": "HDR", "icon": "prism",
        "accent": "#FBBF24", "accent2": "#F59E0B", "tier": "accent",
        "pattern": r"(?i)^(?!.*(?:\bdolby[\s._-]?vision\b|\bdovi\b|\bdbv\b|\bdv\b(?![\s._-]*(?:rip|d))|杜比视界|\bhdr[\s._-]?10|\bhdr[\s._-]?vivid\b|菁彩|\bhlg\b)).*\b(?:hdr|pq10)\b(?!ip)",
    },
    {
        "id": "vis-3d", "group": "gv", "name": "3D Stereo",
        "label": "3D", "sub": "MVC", "tag_left": "3D", "icon": "cube3d",
        "accent": "#22D3EE", "accent2": "#F43F5E", "tier": "prism",
        "pattern": r"(?i)\b(?:3d|hsbs|h[\s._-]?sbs|hou|half[\s._-]?ou|mvc[\s._-]?3d|bluray[\s._-]?3d)\b",
    },
    {
        "id": "vis-sdr", "group": "gv", "name": "SDR",
        "label": "SDR", "sub": "", "tag_left": "SDR", "icon": "prism",
        "accent": "#94A3B8", "accent2": "#64748B", "tier": "silver",
        "pattern": r"(?i)\bsdr\b",
    },

    # =========================================================================
    # 4. DOLBY VISION PROFILE (6)
    # =========================================================================
    {
        "id": "dv-p7-fel", "group": "gdv", "name": "Dolby Vision P7 FEL",
        "label": "DV P7 FEL", "sub": "DUAL LAYER", "tag_left": "P7", "icon": "dolby",
        "accent": "#E879F9", "accent2": "#F5C451", "tier": "gold",
        "pattern": r"(?i)(?:(?:p|profile)[\s._-]?0?7[\s._-]*fel|\bfel[\s._-]*(?:p|profile)?0?7\b|\bdv[\s._-]*fel\b|\bfel\b(?=.*(?:dv|dovi|dolby|p7|profile[\s._-]?7)))",
    },
    {
        "id": "dv-p7-mel", "group": "gdv", "name": "Dolby Vision P7 MEL",
        "label": "DV P7 MEL", "sub": "DUAL LAYER", "tag_left": "P7", "icon": "dolby",
        "accent": "#C084FC", "accent2": "#A855F7", "tier": "accent",
        "pattern": r"(?i)(?:(?:p|profile)[\s._-]?0?7[\s._-]*mel|\bmel[\s._-]*(?:p|profile)?0?7\b|\bdv[\s._-]*mel\b|\bmel\b(?=.*(?:dv|dovi|dolby|p7|profile[\s._-]?7)))",
    },
    {
        "id": "dv-p7", "group": "gdv", "name": "Dolby Vision Profile 7",
        "label": "DV P7", "sub": "PROFILE 7", "tag_left": "P7", "icon": "dolby",
        "accent": "#C084FC", "accent2": "#818CF8", "tier": "accent",
        "pattern": r"(?i)^(?!.*\b(?:fel|mel)\b).*(?:dvhe\.07|dvh1\.07|\b(?:dv|dovi|dbv)?[\s._-]*(?:profile[\s:_ -]*0?7|p[\s._-]?0?7)\b)",
    },
    {
        "id": "dv-p8", "group": "gdv", "name": "Dolby Vision Profile 8",
        "label": "DV P8", "sub": "PROFILE 8", "tag_left": "P8", "icon": "dolby",
        "accent": "#A78BFA", "accent2": "#6366F1", "tier": "accent",
        "pattern": r"(?i)(?:dvhe\.08|dvh1\.08|\b(?:dv|dovi|dbv)?[\s._-]*(?:profile[\s:_ -]*0?8(?:\.[14])?|p[\s._-]?0?8(?:\.[14])?)\b)",
    },
    {
        "id": "dv-p5", "group": "gdv", "name": "Dolby Vision Profile 5",
        "label": "DV P5", "sub": "PROFILE 5", "tag_left": "P5", "icon": "dolby",
        "accent": "#818CF8", "accent2": "#38BDF8", "tier": "accent",
        "pattern": r"(?i)(?:dvhe\.05|dvh1\.05|\b(?:dv|dovi|dbv)?[\s._-]*(?:profile[\s:_ -]*0?5|p[\s._-]?0?5)\b)",
    },
    {
        "id": "dv-p4", "group": "gdv", "name": "Dolby Vision Profile 4",
        "label": "DV P4", "sub": "PROFILE 4", "tag_left": "P4", "icon": "dolby",
        "accent": "#94A3B8", "accent2": "#818CF8", "tier": "silver",
        "pattern": r"(?i)(?:dvhe\.04|dvh1\.04|\b(?:dv|dovi|dbv)?[\s._-]*(?:profile[\s:_ -]*0?4|p[\s._-]?0?4)\b)",
    },

    # =========================================================================
    # 5. VIDEO CODEC (8)
    # =========================================================================
    {
        "id": "vc-av1", "group": "gvc", "name": "AV1",
        "label": "AV1", "sub": "NEXT-GEN", "tag_left": "CODEC", "icon": "chip",
        "accent": "#34D399", "accent2": "#06B6D4", "tier": "accent",
        "pattern": r"(?i)\b(?:av1|av01)\b",
    },
    {
        "id": "vc-hevc", "group": "gvc", "name": "HEVC / H.265",
        "label": "HEVC", "sub": "H.265", "tag_left": "H.265", "icon": "chip",
        "accent": "#10B981", "accent2": "#34D399", "tier": "accent",
        "pattern": r"(?i)(?:\bhevc\b|\b[hx][\s._-]?265\b|\bhvc1\b|\bhev1\b)",
    },
    {
        "id": "vc-avc", "group": "gvc", "name": "AVC / H.264",
        "label": "AVC", "sub": "H.264", "tag_left": "H.264", "icon": "chip",
        "accent": "#2DD4BF", "accent2": "#14B8A6", "tier": "accent",
        "pattern": r"(?i)(?:\bavc\b|\b[hx][\s._-]?264\b|\bavc1\b)",
    },
    {
        "id": "vc-vp9", "group": "gvc", "name": "VP9",
        "label": "VP9", "sub": "", "tag_left": "CODEC", "icon": "chip",
        "accent": "#38BDF8", "accent2": "#22D3EE", "tier": "accent",
        "pattern": r"(?i)\b(?:vp9|vp09)\b",
    },
    {
        "id": "vc-prores", "group": "gvc", "name": "Apple ProRes",
        "label": "PRORES", "sub": "STUDIO", "tag_left": "PRO", "icon": "chip",
        "accent": "#F5C451", "accent2": "#E2E8F0", "tier": "gold",
        "pattern": r"(?i)\bprores\b",
    },
    {
        "id": "vc-vc1", "group": "gvc", "name": "VC-1",
        "label": "VC-1", "sub": "", "tag_left": "CODEC", "icon": "chip",
        "accent": "#94A3B8", "accent2": "#64748B", "tier": "silver",
        "pattern": r"(?i)\bvc[\s._-]?1\b",
    },
    {
        "id": "vc-mpeg2", "group": "gvc", "name": "MPEG-2",
        "label": "MPEG-2", "sub": "", "tag_left": "CODEC", "icon": "chip",
        "accent": "#94A3B8", "accent2": "#64748B", "tier": "silver",
        "pattern": r"(?i)\b(?:mpeg[\s._-]?2|mpeg2|h\.?262)\b",
    },
    {
        "id": "vc-xvid", "group": "gvc", "name": "XviD / DivX",
        "label": "XVID", "sub": "", "tag_left": "CODEC", "icon": "chip",
        "accent": "#78716C", "accent2": "#57534E", "tier": "silver",
        "pattern": r"(?i)\b(?:xvid|divx)\b",
    },

    # =========================================================================
    # 6. BIT DEPTH (3)
    # =========================================================================
    {
        "id": "bd-12bit", "group": "gbd", "name": "12-Bit Color",
        "label": "12-BIT", "sub": "", "tag_left": "COLOR", "icon": "bit",
        "accent": "#F5C451", "accent2": "#38BDF8", "tier": "gold",
        "pattern": r"(?i)(?:\b12[\s._-]?bit\b|\bhi12p\b)",
    },
    {
        "id": "bd-10bit", "group": "gbd", "name": "10-Bit Color",
        "label": "10-BIT", "sub": "", "tag_left": "COLOR", "icon": "bit",
        "accent": "#67E8F9", "accent2": "#38BDF8", "tier": "accent",
        "pattern": r"(?i)(?:\b10[\s._-]?bit\b|\bhi10p\b|\bmain10\b)",
    },
    {
        "id": "bd-8bit", "group": "gbd", "name": "8-Bit Color",
        "label": "8-BIT", "sub": "", "tag_left": "COLOR", "icon": "bit",
        "accent": "#94A3B8", "accent2": "#64748B", "tier": "silver",
        "pattern": r"(?i)\b8[\s._-]?bit\b",
    },

    # =========================================================================
    # 7. AUDIO CODEC (18)
    # =========================================================================
    {
        "id": "aud-atmos-thd", "group": "ga", "name": "Dolby Atmos · TrueHD",
        "label": "ATMOS", "sub": "TRUEHD", "tag_left": "ATMOS", "icon": "dolby",
        "accent": "#38BDF8", "accent2": "#818CF8", "tier": "gold",
        "pattern": r"(?i)^(?=.*\batmos\b)(?=.*\btrue[\s._-]?hd\b)",
    },
    {
        "id": "aud-atmos-ddp", "group": "ga", "name": "Dolby Atmos · DD+",
        "label": "ATMOS", "sub": "DD+", "tag_left": "ATMOS", "icon": "dolby",
        "accent": "#60A5FA", "accent2": "#818CF8", "tier": "accent",
        "pattern": r"(?i)^(?!.*\btrue[\s._-]?hd\b)(?=.*\batmos\b)(?=.*(?:\bdd\+|(?:\bddp|\be[\s._-]?ac[\s._-]?3|\beac3|\bec3|\bdolby[\s._-]?digital[\s._-]?(?:plus|\+))(?:[\s._-]*(?:7\.1|5\.1|2\.0|1\.0))?\b))",
    },
    {
        "id": "aud-atmos", "group": "ga", "name": "Dolby Atmos",
        "label": "DOLBY ATMOS", "sub": "", "tag_left": "ATMOS", "icon": "dolby",
        "accent": "#60A5FA", "accent2": "#38BDF8", "tier": "accent",
        "pattern": r"(?i)^(?!.*\btrue[\s._-]?hd\b)(?!.*(?:\bdd\+|(?:\bddp|\be[\s._-]?ac[\s._-]?3|\beac3|\bec3|\bdolby[\s._-]?digital[\s._-]?(?:plus|\+))(?:[\s._-]*(?:7\.1|5\.1|2\.0|1\.0))?\b)).*(?:\bdolby[\s._-]?atmos\b|\batmos\b|杜比全景声)",
    },
    {
        "id": "aud-dtsx", "group": "ga", "name": "DTS:X",
        "label": "DTS:X", "sub": "", "tag_left": "DTS", "icon": "dts",
        "accent": "#FB923C", "accent2": "#F59E0B", "tier": "gold",
        "pattern": r"(?i)\bdts[\s.:_-]?x\b",
    },
    {
        "id": "aud-truehd", "group": "ga", "name": "Dolby TrueHD",
        "label": "TRUEHD", "sub": "LOSSLESS", "tag_left": "DOLBY", "icon": "dolby",
        "accent": "#38BDF8", "accent2": "#0EA5E9", "tier": "accent",
        "pattern": r"(?i)^(?!.*\batmos\b).*\btrue[\s._-]?hd\b",
    },
    {
        "id": "aud-dtshd-ma", "group": "ga", "name": "DTS-HD Master Audio",
        "label": "DTS-HD MA", "sub": "MASTER", "tag_left": "DTS", "icon": "dts",
        "accent": "#F97316", "accent2": "#FB923C", "tier": "accent",
        "pattern": r"(?i)^(?!.*\bdts[\s.:_-]?x\b).*(?:\bdts[\s._-]?hd[\s._-]*(?:ma|master[\s._-]?audio)\b|\bdts[\s._-]?ma\b)",
    },
    {
        "id": "aud-dtshd-hra", "group": "ga", "name": "DTS-HD HRA",
        "label": "DTS-HD HRA", "sub": "HI-RES", "tag_left": "DTS", "icon": "dts",
        "accent": "#FB923C", "accent2": "#EA580C", "tier": "accent",
        "pattern": r"(?i)^(?!.*\bdts[\s.:_-]?x\b)(?!.*\bdts[\s._-]?(?:hd[\s._-]*)?(?:ma|master[\s._-]?audio)\b).*\bdts[\s._-]?hd[\s._-]*(?:hra|hr|high[\s._-]?res)\b",
    },
    {
        "id": "aud-dtshd", "group": "ga", "name": "DTS-HD",
        "label": "DTS-HD", "sub": "", "tag_left": "DTS", "icon": "dts",
        "accent": "#F59E0B", "accent2": "#D97706", "tier": "accent",
        "pattern": r"(?i)^(?!.*\bdts[\s.:_-]?x\b)(?!.*\bdts[\s._-]?hd[\s._-]*(?:ma|master[\s._-]?audio|hra|hr|high[\s._-]?res)\b).*\bdts[\s._-]?hd\b",
    },
    {
        "id": "aud-dts-es", "group": "ga", "name": "DTS-ES",
        "label": "DTS-ES", "sub": "", "tag_left": "DTS", "icon": "dts",
        "accent": "#F59E0B", "accent2": "#B45309", "tier": "accent",
        "pattern": r"(?i)^(?!.*\bdts[\s.:_-]?(?:x|hd)\b).*\bdts[\s._-]?es\b",
    },
    {
        "id": "aud-dts", "group": "ga", "name": "DTS",
        "label": "DTS", "sub": "", "tag_left": "DTS", "icon": "dts",
        "accent": "#EA580C", "accent2": "#C2410C", "tier": "accent",
        "pattern": r"(?i)^(?!.*\bdts[\s.:_-]?(?:x|hd|ma|es)\b).*\bdts\b",
    },
    {
        "id": "aud-ddp", "group": "ga", "name": "Dolby Digital Plus",
        "label": "DD+", "sub": "EAC3", "tag_left": "DOLBY", "icon": "dolby",
        "accent": "#818CF8", "accent2": "#6366F1", "tier": "accent",
        "pattern": r"(?i)^(?!.*\batmos\b)(?!.*\btrue[\s._-]?hd\b).*(?:\bdd\+|(?:\bddp|\be[\s._-]?ac[\s._-]?3|\beac3|\bec3|\bdolby[\s._-]?digital[\s._-]?(?:plus|\+))(?:[\s._-]*(?:7\.1|5\.1|2\.0|1\.0))?\b)",
    },
    {
        "id": "aud-dd", "group": "ga", "name": "Dolby Digital",
        "label": "DD", "sub": "AC-3", "tag_left": "DOLBY", "icon": "dolby",
        "accent": "#94A3B8", "accent2": "#60A5FA", "tier": "silver",
        "pattern": r"(?i)^(?!.*\batmos\b)(?!.*\btrue[\s._-]?hd\b)(?!.*(?:\bdd\+|(?:\bddp|\be[\s._-]?ac[\s._-]?3|\beac3|\bec3|\bdolby[\s._-]?digital[\s._-]?(?:plus|\+))(?:[\s._-]*(?:7\.1|5\.1|2\.0|1\.0))?\b)).*(?:\bdolby[\s._-]?digital\b(?![\s._-]*(?:plus|\+))|\bac[\s._-]?3(?:[\s._-]*(?:5\.1|2\.0|1\.0))?\b|\bdd(?:[\s._-]*(?:5\.1|2\.0|1\.0))?\b(?!\+))",
    },
    {
        "id": "aud-vivid", "group": "ga", "name": "Audio Vivid 菁彩声",
        "label": "AUDIO VIVID", "sub": "菁彩声", "tag_left": "VIVID", "icon": "wave",
        "accent": "#F472B6", "accent2": "#C084FC", "tier": "prism",
        "pattern": r"(?i)(?:\baudio[\s._-]?vivid\b|菁彩声)",
    },
    {
        "id": "aud-lpcm", "group": "ga", "name": "LPCM",
        "label": "LPCM", "sub": "RAW", "tag_left": "HI-RES", "icon": "wave",
        "accent": "#FDE047", "accent2": "#F59E0B", "tier": "gold",
        "pattern": r"(?i)\b(?:l?pcm)\b",
    },
    {
        "id": "aud-flac", "group": "ga", "name": "FLAC",
        "label": "FLAC", "sub": "LOSSLESS", "tag_left": "HI-RES", "icon": "wave",
        "accent": "#FDE047", "accent2": "#FBBF24", "tier": "gold",
        "pattern": r"(?i)\bflac\b",
    },
    {
        "id": "aud-opus", "group": "ga", "name": "OPUS",
        "label": "OPUS", "sub": "", "tag_left": "AUDIO", "icon": "wave",
        "accent": "#2DD4BF", "accent2": "#06B6D4", "tier": "accent",
        "pattern": r"(?i)\bopus\b",
    },
    {
        "id": "aud-aac", "group": "ga", "name": "AAC",
        "label": "AAC", "sub": "", "tag_left": "AUDIO", "icon": "wave",
        "accent": "#94A3B8", "accent2": "#64748B", "tier": "silver",
        "pattern": r"(?i)\b(?:he[\s._-]?)?aac(?:[\s._-]?2\.0|[\s._-]?5\.1)?\b",
    },
    {
        "id": "aud-mp3", "group": "ga", "name": "MP3",
        "label": "MP3", "sub": "", "tag_left": "AUDIO", "icon": "wave",
        "accent": "#78716C", "accent2": "#57534E", "tier": "silver",
        "pattern": r"(?i)\bmp3\b",
    },

    # =========================================================================
    # 8. AUDIO CHANNELS (7)
    # =========================================================================
    {
        "id": "ch-714", "group": "gc", "name": "7.1.4 Spatial",
        "label": "7.1.4", "sub": "SPATIAL", "tag_left": "CH", "icon": "speaker",
        "accent": "#F5C451", "accent2": "#C084FC", "tier": "gold",
        "pattern": r"(?i)\b(?:7\.1\.4|9\.1\.4|9\.1\.6)\b",
    },
    {
        "id": "ch-71", "group": "gc", "name": "7.1 Surround",
        "label": "7.1", "sub": "CH", "tag_left": "CH", "icon": "speaker",
        "accent": "#E2C07D", "accent2": "#F59E0B", "tier": "accent",
        "pattern": r"(?i)(?:\b7\.1\b(?![\s._-]?4)|\b8ch\b|(?<=[a-z+])7\.1\b)",
    },
    {
        "id": "ch-61", "group": "gc", "name": "6.1 Surround",
        "label": "6.1", "sub": "CH", "tag_left": "CH", "icon": "speaker",
        "accent": "#E2C07D", "accent2": "#D97706", "tier": "accent",
        "pattern": r"(?i)(?:\b6\.1\b|\b7ch\b)",
    },
    {
        "id": "ch-512", "group": "gc", "name": "5.1.2 Spatial",
        "label": "5.1.2", "sub": "SPATIAL", "tag_left": "CH", "icon": "speaker",
        "accent": "#E2C07D", "accent2": "#38BDF8", "tier": "accent",
        "pattern": r"(?i)\b5\.1\.2\b",
    },
    {
        "id": "ch-51", "group": "gc", "name": "5.1 Surround",
        "label": "5.1", "sub": "CH", "tag_left": "CH", "icon": "speaker",
        "accent": "#CBD5E1", "accent2": "#94A3B8", "tier": "silver",
        "pattern": r"(?i)(?:\b5\.1\b(?![\s._-]?2)|\b6ch\b|(?<=[a-z+])5\.1\b)",
    },
    {
        "id": "ch-20", "group": "gc", "name": "2.0 Stereo",
        "label": "2.0", "sub": "STEREO", "tag_left": "CH", "icon": "speaker",
        "accent": "#94A3B8", "accent2": "#64748B", "tier": "silver",
        "pattern": r"(?i)(?:\b2\.0\b|\bstereo\b|\b2ch\b|(?<=[a-z+])2\.0\b)",
    },
    {
        "id": "ch-10", "group": "gc", "name": "1.0 Mono",
        "label": "1.0", "sub": "MONO", "tag_left": "CH", "icon": "speaker",
        "accent": "#78716C", "accent2": "#57534E", "tier": "silver",
        "pattern": r"(?i)(?:\b1\.0\b|\bmono\b|\b1ch\b)",
    },

    # =========================================================================
    # 9. FRAME RATE (7)
    # =========================================================================
    {
        "id": "fps-120", "group": "gfps", "name": "120 FPS",
        "label": "120", "sub": "FPS", "tag_left": "FPS", "icon": "fps",
        "accent": "#38BDF8", "accent2": "#C084FC", "tier": "gold",
        "pattern": r"(?i)\b120[\s._-]?(?:fps|hz)\b",
    },
    {
        "id": "fps-60", "group": "gfps", "name": "60 FPS",
        "label": "60", "sub": "FPS", "tag_left": "FPS", "icon": "fps",
        "accent": "#38BDF8", "accent2": "#22D3EE", "tier": "accent",
        "pattern": r"(?i)(?:\b(?:60|59\.94)[\s._-]?(?:fps|hz)\b|\bhfr\b|60帧)",
    },
    {
        "id": "fps-50", "group": "gfps", "name": "50 FPS",
        "label": "50", "sub": "FPS", "tag_left": "FPS", "icon": "fps",
        "accent": "#22D3EE", "accent2": "#0EA5E9", "tier": "accent",
        "pattern": r"(?i)\b50[\s._-]?(?:fps|hz)\b",
    },
    {
        "id": "fps-48", "group": "gfps", "name": "48 FPS",
        "label": "48", "sub": "FPS", "tag_left": "FPS", "icon": "fps",
        "accent": "#67E8F9", "accent2": "#38BDF8", "tier": "accent",
        "pattern": r"(?i)\b48[\s._-]?(?:fps|hz)\b",
    },
    {
        "id": "fps-30", "group": "gfps", "name": "30 FPS",
        "label": "30", "sub": "FPS", "tag_left": "FPS", "icon": "fps",
        "accent": "#94A3B8", "accent2": "#64748B", "tier": "silver",
        "pattern": r"(?i)\b(?:30|29\.97)[\s._-]?(?:fps|hz)\b",
    },
    {
        "id": "fps-25", "group": "gfps", "name": "25 FPS",
        "label": "25", "sub": "FPS", "tag_left": "FPS", "icon": "fps",
        "accent": "#94A3B8", "accent2": "#64748B", "tier": "silver",
        "pattern": r"(?i)\b25[\s._-]?(?:fps|hz)\b",
    },
    {
        "id": "fps-24", "group": "gfps", "name": "24 FPS Cinema",
        "label": "24", "sub": "FPS", "tag_left": "FPS", "icon": "fps",
        "accent": "#CBD5E1", "accent2": "#94A3B8", "tier": "silver",
        "pattern": r"(?i)\b(?:24|23\.976|23\.98)[\s._-]?(?:fps|hz)\b",
    },

    # =========================================================================
    # 10. EDITION & IMAX (9)
    # =========================================================================
    {
        "id": "ed-imax-e", "group": "ged", "name": "IMAX Enhanced",
        "label": "IMAX", "sub": "ENHANCED", "tag_left": "IMAX", "icon": "imax",
        "accent": "#3B82F6", "accent2": "#38BDF8", "tier": "gold",
        "pattern": r"(?i)(?:\bimax[\s._-]?enhanced\b|^(?=.*\b(?:dsnp|disney\+|bcore)\b)(?=.*\bweb[\s._-]?(?:dl|rip)\b)(?=.*\b(?<!non[\s._-])imax\b))",
    },
    {
        "id": "ed-imax", "group": "ged", "name": "IMAX",
        "label": "IMAX", "sub": "", "tag_left": "IMAX", "icon": "imax",
        "accent": "#60A5FA", "accent2": "#2563EB", "tier": "accent",
        "pattern": r"(?i)^(?!.*\bimax[\s._-]?enhanced\b)(?!.*(?:\b(?:dsnp|disney\+|bcore)\b(?=.*\bweb[\s._-]?(?:dl|rip)\b))).*\b(?<!non[\s._-])imax\b",
    },
    {
        "id": "ed-openmatte", "group": "ged", "name": "Open Matte",
        "label": "OPEN MATTE", "sub": "", "tag_left": "RATIO", "icon": "imax",
        "accent": "#38BDF8", "accent2": "#818CF8", "tier": "accent",
        "pattern": r"(?i)\bopen[\s._-]?matte\b",
    },
    {
        "id": "ed-criterion", "group": "ged", "name": "Criterion Collection",
        "label": "CRITERION", "sub": "CC", "tag_left": "CC", "icon": "star",
        "accent": "#F5C451", "accent2": "#E2E8F0", "tier": "gold",
        "pattern": r"(?i)(?:\bcriterion\b|\bcc[\s._-]?edition\b)",
    },
    {
        "id": "ed-dircut", "group": "ged", "name": "Director's Cut",
        "label": "DIRECTOR'S CUT", "sub": "", "tag_left": "CUT", "icon": "star",
        "accent": "#FBBF24", "accent2": "#F59E0B", "tier": "accent",
        "pattern": r"(?i)(?:\bdirector'?s?[\s._-]?cut\b|导演剪辑版)",
    },
    {
        "id": "ed-extended", "group": "ged", "name": "Extended / Uncut",
        "label": "EXTENDED", "sub": "", "tag_left": "CUT", "icon": "star",
        "accent": "#F59E0B", "accent2": "#EA580C", "tier": "accent",
        "pattern": r"(?i)(?:\b(?:extended|unrated|uncut|theatrical[\s._-]?cut|final[\s._-]?cut)\b|加长版|未删减)",
    },
    {
        "id": "ed-remastered", "group": "ged", "name": "Remastered",
        "label": "REMASTERED", "sub": "", "tag_left": "RESTORE", "icon": "star",
        "accent": "#E2C07D", "accent2": "#F5C451", "tier": "accent",
        "pattern": r"(?i)^(?!.*\bcriterion\b).*(?:\b(?:remastered|restored|4k[\s._-]?restoration)\b|重制版|修复版)",
    },
    {
        "id": "ed-hybrid", "group": "ged", "name": "Hybrid",
        "label": "HYBRID", "sub": "", "tag_left": "MIX", "icon": "star",
        "accent": "#A78BFA", "accent2": "#38BDF8", "tier": "accent",
        "pattern": r"(?i)\bhybrid\b",
    },
    {
        "id": "ed-proper", "group": "ged", "name": "Proper / Repack",
        "label": "PROPER", "sub": "REPACK", "tag_left": "FIX", "icon": "star",
        "accent": "#94A3B8", "accent2": "#64748B", "tier": "silver",
        "pattern": r"(?i)\b(?:proper|repack)\b",
    },

    # =========================================================================
    # 11. STREAMING PLATFORMS (10)
    # =========================================================================
    {
        "id": "sp-netflix", "group": "gsp", "name": "Netflix",
        "label": "NETFLIX", "sub": "", "tag_left": "N", "icon": "sp_nf",
        "accent": "#E50914", "accent2": "#B91C1C", "tier": "accent",
        "pattern": r"(?i)\b(?:netflix|nf)\b(?=(?:[\s._-]|$))",
    },
    {
        "id": "sp-apple", "group": "gsp", "name": "Apple TV+",
        "label": "APPLE TV+", "sub": "", "tag_left": "TV+", "icon": "sp_apple",
        "accent": "#F8FAFC", "accent2": "#94A3B8", "tier": "silver",
        "pattern": r"(?i)\b(?:atvp|apple[\s._-]?tv\+?)\b",
    },
    {
        "id": "sp-disney", "group": "gsp", "name": "Disney+",
        "label": "DISNEY+", "sub": "", "tag_left": "D+", "icon": "sp_disney",
        "accent": "#38BDF8", "accent2": "#1D4ED8", "tier": "accent",
        "pattern": r"(?i)\b(?:dsnp|disney\+?|ds\+)\b",
    },
    {
        "id": "sp-max", "group": "gsp", "name": "Max / HBO",
        "label": "MAX", "sub": "HBO", "tag_left": "HBO", "icon": "sp_max",
        "accent": "#6366F1", "accent2": "#3B82F6", "tier": "accent",
        "pattern": r"(?i)\b(?:hmax|hbo[\s._-]?max|max[\s._-]?web)\b",
    },
    {
        "id": "sp-prime", "group": "gsp", "name": "Prime Video",
        "label": "PRIME", "sub": "VIDEO", "tag_left": "AMZN", "icon": "sp_prime",
        "accent": "#00A8E1", "accent2": "#0284C7", "tier": "accent",
        "pattern": r"(?i)\b(?:amzn|amazon|prime[\s._-]?video)\b",
    },
    {
        "id": "sp-hulu", "group": "gsp", "name": "Hulu",
        "label": "HULU", "sub": "", "tag_left": "HULU", "icon": "sp_play",
        "accent": "#1CE783", "accent2": "#10B981", "tier": "accent",
        "pattern": r"(?i)\bhulu\b",
    },
    {
        "id": "sp-paramount", "group": "gsp", "name": "Paramount+",
        "label": "PARAMOUNT+", "sub": "", "tag_left": "P+", "icon": "sp_play",
        "accent": "#3B82F6", "accent2": "#60A5FA", "tier": "accent",
        "pattern": r"(?i)\b(?:pmtp|paramount\+?)\b",
    },
    {
        "id": "sp-peacock", "group": "gsp", "name": "Peacock",
        "label": "PEACOCK", "sub": "", "tag_left": "PCOK", "icon": "sp_play",
        "accent": "#FBBF24", "accent2": "#34D399", "tier": "prism",
        "pattern": r"(?i)\b(?:pcok|peacock)\b",
    },
    {
        "id": "sp-crunchy", "group": "gsp", "name": "Crunchyroll",
        "label": "CRUNCHYROLL", "sub": "", "tag_left": "CR", "icon": "sp_play",
        "accent": "#F97316", "accent2": "#EA580C", "tier": "accent",
        "pattern": r"(?i)\b(?:crunchyroll|cr[\s._-]?web)\b",
    },
    {
        "id": "sp-bilibili", "group": "gsp", "name": "Bilibili 哔哩哔哩",
        "label": "BILIBILI", "sub": "", "tag_left": "B站", "icon": "sp_bili",
        "accent": "#FB7299", "accent2": "#23ADE5", "tier": "accent",
        "pattern": r"(?i)(?:\bbilibili\b|\bb[\s._-]?global\b|哔哩哔哩|b站)",
    },

    # =========================================================================
    # 12. AUDIO LANGUAGE (7)
    # =========================================================================
    {
        "id": "lang-mc", "group": "gla", "name": "国粤双语",
        "label": "国粤双语", "sub": "", "tag_left": "音轨", "icon": "lang",
        "accent": "#F5C451", "accent2": "#FB7185", "tier": "gold",
        "pattern": r"(?i)(?:国粤|粤国|国粤双语|国配.*粤配|mandarin.*cantonese|cantonese.*mandarin)",
    },
    {
        "id": "lang-zh", "group": "gla", "name": "国语配音",
        "label": "国语", "sub": "CN", "tag_left": "音轨", "icon": "lang",
        "accent": "#FB7185", "accent2": "#F43F5E", "tier": "accent",
        "pattern": r"(?i)^(?!.*(?:国粤|粤国|粤语|粤配|\bcantonese\b)).*(?:国语|国配|普通话|台配|上译|公映国语|\bmandarin\b|\bcmn\b)",
    },
    {
        "id": "lang-yue", "group": "gla", "name": "粤语配音",
        "label": "粤语", "sub": "HK", "tag_left": "音轨", "icon": "lang",
        "accent": "#FBBF24", "accent2": "#F59E0B", "tier": "accent",
        "pattern": r"(?i)^(?!.*(?:国粤|粤国|国语|国配|\bmandarin\b)).*(?:粤语|粤配|\bcantonese\b|\byue\b)",
    },
    {
        "id": "lang-multi", "group": "gla", "name": "Multi / Dual Audio",
        "label": "MULTI", "sub": "AUDIO", "tag_left": "音轨", "icon": "lang",
        "accent": "#34D399", "accent2": "#10B981", "tier": "accent",
        "pattern": r"(?i)(?:\bmulti\b|\bdual[\s._-]?audio\b|多音轨|双音轨)",
    },
    {
        "id": "lang-en", "group": "gla", "name": "English Audio",
        "label": "ENG", "sub": "", "tag_left": "LANG", "icon": "lang",
        "accent": "#94A3B8", "accent2": "#60A5FA", "tier": "silver",
        "pattern": r"(?i)(?:\benglish\b|\beng\b|英语)",
    },
    {
        "id": "lang-ja", "group": "gla", "name": "Japanese Audio",
        "label": "JPN", "sub": "", "tag_left": "LANG", "icon": "lang",
        "accent": "#FDA4AF", "accent2": "#F472B6", "tier": "accent",
        "pattern": r"(?i)(?:\bjapanese\b|\bjpn\b|\bjap\b|日语)",
    },
    {
        "id": "lang-ko", "group": "gla", "name": "Korean Audio",
        "label": "KOR", "sub": "", "tag_left": "LANG", "icon": "lang",
        "accent": "#67E8F9", "accent2": "#38BDF8", "tier": "accent",
        "pattern": r"(?i)(?:\bkorean\b|\bkor\b|韩语)",
    },

    # =========================================================================
    # 13. SUBTITLES (3)
    # =========================================================================
    {
        "id": "sub-ass", "group": "gsub", "name": "特效字幕",
        "label": "特效字幕", "sub": "ASS", "tag_left": "SUB", "icon": "sub",
        "accent": "#F5C451", "accent2": "#F472B6", "tier": "gold",
        "pattern": r"(?i)(?:特效字幕|特效简繁|简繁特效|\bass[\s._-]?sub\b|特效中字)",
    },
    {
        "id": "sub-bilingual", "group": "gsub", "name": "双语字幕",
        "label": "双语字幕", "sub": "", "tag_left": "SUB", "icon": "sub",
        "accent": "#34D399", "accent2": "#38BDF8", "tier": "accent",
        "pattern": r"(?i)^(?!.*(?:特效字幕|特效简繁|简繁特效|\bass[\s._-]?sub\b|特效中字)).*(?:双语字幕|中英双字|中英字幕|简英|繁英|英中|中日双字|中韩双字)",
    },
    {
        "id": "sub-zh", "group": "gsub", "name": "中文字幕",
        "label": "中文字幕", "sub": "ZH", "tag_left": "SUB", "icon": "sub",
        "accent": "#FDA4AF", "accent2": "#FB7185", "tier": "accent",
        "pattern": r"(?i)^(?!.*(?:特效字幕|特效简繁|简繁特效|\bass[\s._-]?sub\b|特效中字|双语字幕|中英双字|中英字幕|简英|繁英|英中)).*(?:中字|中文字幕|简繁|简体|繁体|内封中字|内嵌中字|官译|\bchs\b|\bcht\b|\bchi\b|\bchinese[\s._-]?sub\b)",
    },
]

if __name__ == "__main__":
    print(f"Total groups: {len(GROUPS)}")
    print(f"Total badges: {len(BADGES)}")
    ids = [b["id"] for b in BADGES]
    assert len(ids) == len(set(ids)), "Duplicate badge IDs!"
    gids = {g["id"] for g in GROUPS}
    for b in BADGES:
        assert b["group"] in gids, f"Unknown group {b['group']}"
    print("Catalog integrity OK!")
