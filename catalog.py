"""
CineBadges Grand Slam — 200-Badge Flagship Catalog & Self-Exclusive Regex Engine
15 mutually-exclusive groups, engineered to work with ZERO duplicate matches in BOTH:
  - Group-exclusive players (e.g., Nuvio Android)
  - Independent all-filter players (e.g., iOS / macOS / Apple TV players that evaluate every regex)
"""

GROUPS = [
    {"id": "gr",    "name": "Resolution",           "name_zh": "分辨率",       "color": "#FFF5C451", "borderColor": "#00000000", "isExpanded": True},
    {"id": "gs",    "name": "Source",               "name_zh": "片源封装",     "color": "#FF38BDF8", "borderColor": "#00000000", "isExpanded": True},
    {"id": "gdisc", "name": "Disc Capacity",        "name_zh": "蓝光碟规格",   "color": "#FF60A5FA", "borderColor": "#00000000", "isExpanded": True},
    {"id": "gv",    "name": "Dynamic Range & 3D",   "name_zh": "动态范围与3D", "color": "#FFC084FC", "borderColor": "#00000000", "isExpanded": True},
    {"id": "gdv",   "name": "Dolby Vision Profile", "name_zh": "杜比视界规格", "color": "#FFA78BFA", "borderColor": "#00000000", "isExpanded": True},
    {"id": "gvc",   "name": "Video Codec",          "name_zh": "视频编码",     "color": "#FF34D399", "borderColor": "#00000000", "isExpanded": True},
    {"id": "gctn",  "name": "Container",            "name_zh": "封装格式",     "color": "#FF38BDF8", "borderColor": "#00000000", "isExpanded": True},
    {"id": "gbd",   "name": "Bit Depth",            "name_zh": "色深",         "color": "#FF67E8F9", "borderColor": "#00000000", "isExpanded": True},
    {"id": "gcs",   "name": "Color Space & Chroma", "name_zh": "色域与采样",   "color": "#FFFB923C", "borderColor": "#00000000", "isExpanded": True},
    {"id": "ga",    "name": "Audio Codec",          "name_zh": "音频格式",     "color": "#FF818CF8", "borderColor": "#00000000", "isExpanded": True},
    {"id": "gc",    "name": "Audio Channels",       "name_zh": "声道布局",     "color": "#FFE2C07D", "borderColor": "#00000000", "isExpanded": True},
    {"id": "gfps",  "name": "Frame Rate",           "name_zh": "帧率",         "color": "#FF38BDF8", "borderColor": "#00000000", "isExpanded": True},
    {"id": "ged",   "name": "Edition & IMAX",       "name_zh": "特供版本",     "color": "#FFFBBF24", "borderColor": "#00000000", "isExpanded": True},
    {"id": "gsp",   "name": "Streaming",            "name_zh": "流媒体平台",   "color": "#FFF472B6", "borderColor": "#00000000", "isExpanded": True},
    {"id": "gla",   "name": "Audio Language",       "name_zh": "音轨语言",     "color": "#FF4ADE80", "borderColor": "#00000000", "isExpanded": True},
    {"id": "gsub",  "name": "Subtitles",            "name_zh": "字幕规格",     "color": "#FFFDA4AF", "borderColor": "#00000000", "isExpanded": True},
    {"id": "gsfmt", "name": "Subtitle Format",      "name_zh": "字幕格式",     "color": "#FF67E8F9", "borderColor": "#00000000", "isExpanded": True},
]

# Reusable negative lookahead fragments (using [\s\S]* so multi-line Title\nMediaInfo ALWAYS matches!)
_NO_DV = r"(?![\s\S]*(?:\bdolby[\s._-]?vision\b|\bdovi(?:with[a-z0-9+]+)?\b|\bdbv\b|\bdv\b(?![\s._-]*(?:rip|d))|杜比视界))"
_NO_HDR_ANY = r"(?![\s\S]*(?:\bhdr[\s._-]?10|\bhdr[\s._-]?vivid\b|菁彩|\bhlg\b|\bhdr\b(?!ip)|\bpq10\b))"
_NO_HDR10_OR_HDR = r"(?![\s\S]*(?:\bhdr[\s._-]?10|\bhdr\b(?!ip)|\bpq10\b))"
_NO_HI_SRC = r"(?![\s\S]*(?:remux\b|\bbdmv\b|\bbd[\s._-]?iso\b|\buhd[\s._-]?iso\b|原盘))"
_NO_ATMOS_THD = r"(?![\s\S]*\batmos\b)(?![\s\S]*\btrue[\s._-]?hd\b)"
_DDP_CORE = r"(?:\bdd\+|\bdolby[\s._-]?digital[\s._-]*\+|(?:\bddp|\be[\s._-]?ac[\s._-]?3|\beac3|\bec3|\bdolby[\s._-]?digital[\s._-]?plus)(?:[\s._-]*(?:7\.1|5\.1|2\.0|1\.0))?\b)"
_NO_DTS_HI = r"(?![\s\S]*\bdts[\s.:_-]?x\b)(?![\s\S]*\bdts[\s._-]?(?:hd|ma|es|96|neo)\b)"

# Strictly one-way resolution tiers (supporting full 16:9 AND cropped CinemaScope / 2:1 / 4:3 WxH!)
_RES_8K   = r"(?:\b4320[pi]?\b|\b8[\s._-]?k\b|\bfuhd\b|(?:7680|8192)\s*[x×*]\s*\d{3,4})"
_RES_4K   = r"(?:\b2160[pi]?\b|\b4[\s._-]?k\b|\buhd\b|(?:3840|4096)\s*[x×*]\s*\d{3,4}|\d{3,4}\s*[x×*]\s*2160)"
_RES_2K   = r"(?:\b1440[pi]?\b|\b2[\s._-]?k\b|\bqhd\b|(?:2560|2048)\s*[x×*]\s*\d{3,4}|\d{3,4}\s*[x×*]\s*1440)"
_RES_1080 = r"(?:\b1080[pi]?\b|\bfhd\b|\bfull[\s._-]?hd\b|1920\s*[x×*]\s*\d{3,4}|\d{3,4}\s*[x×*]\s*1080)"
_RES_720  = r"(?:\b720[pi]?\b|1280\s*[x×*]\s*\d{3,4}|\d{3,4}\s*[x×*]\s*720)"
_RES_576  = r"(?:\b576[pi]?\b|(?:720|768|1024)\s*[x×*]\s*576)"
_RES_480  = r"(?:\b480[pi]?\b|\bsdtv\b|(?:640|720|854)\s*[x×*]\s*480)"
_RES_360  = r"\b(?:360|240)[pi]?\b"

BADGES = [
    # =========================================================================
    # 1. RESOLUTION (8)
    # =========================================================================
    {
        "id": "res-8k", "group": "gr", "name": "8K Ultra HD",
        "label": "8K", "sub": "UHD", "tag_left": "8K", "icon": "res",
        "accent": "#F5C451", "accent2": "#F97316", "tier": "gold",
        "pattern": r"(?i)" + _RES_8K,
    },
    {
        "id": "res-4k", "group": "gr", "name": "4K Ultra HD",
        "label": "4K", "sub": "UHD", "tag_left": "4K", "icon": "res",
        "accent": "#F5C451", "accent2": "#FBBF24", "tier": "gold",
        "pattern": r"(?i)^(?![\s\S]*" + _RES_8K + r")[\s\S]*" + _RES_4K,
    },
    {
        "id": "res-2k", "group": "gr", "name": "2K QHD",
        "label": "2K", "sub": "QHD", "tag_left": "2K", "icon": "res",
        "accent": "#38BDF8", "accent2": "#818CF8", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*(?:" + _RES_8K + r"|" + _RES_4K + r"))[\s\S]*" + _RES_2K,
    },
    {
        "id": "res-1080p", "group": "gr", "name": "1080p Full HD",
        "label": "1080p", "sub": "FHD", "tag_left": "FHD", "icon": "res",
        "accent": "#E2E8F0", "accent2": "#94A3B8", "tier": "silver",
        "pattern": r"(?i)^(?![\s\S]*(?:" + _RES_8K + r"|" + _RES_4K + r"|" + _RES_2K + r"))[\s\S]*" + _RES_1080,
    },
    {
        "id": "res-720p", "group": "gr", "name": "720p HD",
        "label": "720p", "sub": "HD", "tag_left": "HD", "icon": "res",
        "accent": "#94A3B8", "accent2": "#64748B", "tier": "silver",
        "pattern": r"(?i)^(?![\s\S]*(?:" + _RES_8K + r"|" + _RES_4K + r"|" + _RES_2K + r"|" + _RES_1080 + r"))[\s\S]*" + _RES_720,
    },
    {
        "id": "res-576p", "group": "gr", "name": "576p PAL",
        "label": "576p", "sub": "PAL", "tag_left": "PAL", "icon": "res",
        "accent": "#94A3B8", "accent2": "#64748B", "tier": "silver",
        "pattern": r"(?i)^(?![\s\S]*(?:" + _RES_8K + r"|" + _RES_4K + r"|" + _RES_2K + r"|" + _RES_1080 + r"|" + _RES_720 + r"))[\s\S]*" + _RES_576,
    },
    {
        "id": "res-480p", "group": "gr", "name": "480p SD",
        "label": "480p", "sub": "SD", "tag_left": "SD", "icon": "res",
        "accent": "#78716C", "accent2": "#57534E", "tier": "silver",
        "pattern": r"(?i)^(?![\s\S]*(?:" + _RES_8K + r"|" + _RES_4K + r"|" + _RES_2K + r"|" + _RES_1080 + r"|" + _RES_720 + r"|" + _RES_576 + r"))[\s\S]*" + _RES_480,
    },
    {
        "id": "res-360p", "group": "gr", "name": "360p LD",
        "label": "360p", "sub": "LD", "tag_left": "LD", "icon": "res",
        "accent": "#78716C", "accent2": "#57534E", "tier": "silver",
        "pattern": r"(?i)^(?![\s\S]*(?:" + _RES_8K + r"|" + _RES_4K + r"|" + _RES_2K + r"|" + _RES_1080 + r"|" + _RES_720 + r"|" + _RES_576 + r"|" + _RES_480 + r"))[\s\S]*" + _RES_360,
    },

    # =========================================================================
    # 2. SOURCE & RELEASE (21)
    # =========================================================================
    {
        "id": "src-uhd-remux", "group": "gs", "name": "UHD REMUX",
        "label": "UHD REMUX", "sub": "MASTER", "tag_left": "UHD", "icon": "remux",
        "accent": "#38BDF8", "accent2": "#6366F1", "tier": "gold",
        "pattern": r"(?i)^(?=[\s\S]*(?:\buhd\b|\b2160[pi]?\b|\b4k\b))(?=[\s\S]*\b(?:bd|hd)?remux\b)(?![\s\S]*\bdvd[\s._-]?remux\b)",
    },
    {
        "id": "src-remux", "group": "gs", "name": "REMUX",
        "label": "REMUX", "sub": "LOSSLESS", "tag_left": "BD", "icon": "remux",
        "accent": "#38BDF8", "accent2": "#0EA5E9", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*(?:\buhd\b|\b2160[pi]?\b|\b4k\b|\bdvd[\s._-]?remux\b))[\s\S]*\b(?:bd|hd)?remux\b",
    },
    {
        "id": "src-dvd-remux", "group": "gs", "name": "DVD REMUX",
        "label": "DVD REMUX", "sub": "ARCHIVE", "tag_left": "DVD", "icon": "remux",
        "accent": "#CBD5E1", "accent2": "#60A5FA", "tier": "silver",
        "pattern": r"(?i)\bdvd[\s._-]?remux\b",
    },
    {
        "id": "src-uhd-bdmv", "group": "gs", "name": "UHD BDMV 原盘",
        "label": "UHD BDMV", "sub": "原盘", "tag_left": "原盘", "icon": "disc",
        "accent": "#60A5FA", "accent2": "#A855F7", "tier": "gold",
        "pattern": r"(?i)^(?=[\s\S]*(?:\buhd\b|\b2160[pi]?\b|\b4k\b))(?=[\s\S]*(?:\bbdmv\b|\bcomplete[\s._-]?uhd\b|\buhd[\s._-]?iso\b|原盘))(?![\s\S]*remux\b)",
    },
    {
        "id": "src-bdmv", "group": "gs", "name": "BDMV 原盘",
        "label": "BDMV", "sub": "原盘", "tag_left": "原盘", "icon": "disc",
        "accent": "#60A5FA", "accent2": "#3B82F6", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*(?:\buhd\b|\b2160[pi]?\b|\b4k\b|remux\b))[\s\S]*(?:\bbdmv\b|\bbd[\s._-]?iso\b|\bcomplete[\s._-]?bluray\b|蓝光原盘|原盘)",
    },
    {
        "id": "src-uhd-bluray", "group": "gs", "name": "Ultra HD Blu-ray",
        "label": "UHD BLU-RAY", "sub": "", "tag_left": "UHD", "icon": "disc",
        "accent": "#3B82F6", "accent2": "#38BDF8", "tier": "accent",
        "pattern": r"(?i)^" + _NO_HI_SRC + r"(?=(?:[\s\S]*\b(?:uhd|ultra[\s._-]?hd)[\s._-]*(?:blu[\s._-]?ray|bluray|bd)\b|(?=[\s\S]*(?:\b2160[pi]?\b|\b4k\b))(?=[\s\S]*\b(?:blu[\s._-]?ray|bluray)\b)))",
    },
    {
        "id": "src-bluray", "group": "gs", "name": "Blu-ray",
        "label": "BLU-RAY", "sub": "", "tag_left": "DISC", "icon": "disc",
        "accent": "#38BDF8", "accent2": "#0284C7", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*(?:\buhd\b|\bultra[\s._-]?hd\b|\b2160[pi]?\b|\b4k\b))" + _NO_HI_SRC + r"[\s\S]*\b(?:blu[\s._-]?ray|bluray|bd[\s._-]?rip|bdrip|brrip)\b",
    },
    {
        "id": "src-web-dl", "group": "gs", "name": "WEB-DL",
        "label": "WEB-DL", "sub": "", "tag_left": "WEB", "icon": "web",
        "accent": "#2DD4BF", "accent2": "#06B6D4", "tier": "accent",
        "pattern": r"(?i)^" + _NO_HI_SRC + r"(?![\s\S]*\b(?:blu[\s._-]?ray|bluray)\b)[\s\S]*\b(?:web[\s._-]?dl|webdl)\b",
    },
    {
        "id": "src-webrip", "group": "gs", "name": "WEBRip",
        "label": "WEBRIP", "sub": "", "tag_left": "WEB", "icon": "web",
        "accent": "#14B8A6", "accent2": "#0D9488", "tier": "accent",
        "pattern": r"(?i)^" + _NO_HI_SRC + r"(?![\s\S]*\b(?:web[\s._-]?dl|webdl|blu[\s._-]?ray|bluray)\b)[\s\S]*\b(?:web[\s._-]?rip|webrip)\b",
    },
    {
        "id": "src-web", "group": "gs", "name": "WEB Stream",
        "label": "WEB", "sub": "STREAM", "tag_left": "WEB", "icon": "web",
        "accent": "#22D3EE", "accent2": "#0EA5E9", "tier": "accent",
        "pattern": r"(?i)^" + _NO_HI_SRC + r"(?![\s\S]*\b(?:web[\s._-]?dl|webdl|web[\s._-]?rip|webrip|blu[\s._-]?ray|bluray|hdtv|uhdtv)\b)[\s\S]*\bweb\b(?![\s._-]?(?:dl|rip|m))",
    },
    {
        "id": "src-uhdtv", "group": "gs", "name": "UHDTV 4K Broadcast",
        "label": "UHDTV", "sub": "4K", "tag_left": "4KTV", "icon": "tv",
        "accent": "#4ADE80", "accent2": "#22D3EE", "tier": "accent",
        "pattern": r"(?i)(?:\buhd[\s._-]?tv\b|\buhdtv\b|\bbs4k\b|4k电视)",
    },
    {
        "id": "src-hdtv", "group": "gs", "name": "HDTV",
        "label": "HDTV", "sub": "", "tag_left": "TV", "icon": "tv",
        "accent": "#A3E635", "accent2": "#22C55E", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*\b(?:uhd[\s._-]?tv|uhdtv|bs4k)\b)[\s\S]*\b(?:hd[\s._-]?tv|hdtv|pdtv|dsr|satrip)\b",
    },
    {
        "id": "src-hdrip", "group": "gs", "name": "HDRip",
        "label": "HDRIP", "sub": "", "tag_left": "RIP", "icon": "web",
        "accent": "#FBBF24", "accent2": "#D97706", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*\b(?:hc[\s._-]?hdrip)\b)[\s\S]*\b(?:hd[\s._-]?rip|hdrip)\b",
    },
    {
        "id": "src-dvd", "group": "gs", "name": "DVD",
        "label": "DVD", "sub": "RIP", "tag_left": "DVD", "icon": "disc",
        "accent": "#CBD5E1", "accent2": "#94A3B8", "tier": "silver",
        "pattern": r"(?i)^(?![\s\S]*\bdvd[\s._-]?(?:remux|scr)\b)[\s\S]*\b(?:dvd[\s._-]?rip|dvdrip|dvdr|dvd[59]|ntsc[\s._-]?dvd)\b",
    },
    {
        "id": "src-laserdisc", "group": "gs", "name": "LaserDisc",
        "label": "LASERDISC", "sub": "LD", "tag_left": "LD", "icon": "disc",
        "accent": "#F5C451", "accent2": "#A855F7", "tier": "gold",
        "pattern": r"(?i)\b(?:laser[\s._-]?disc|ld[\s._-]?rip)\b",
    },
    {
        "id": "src-vhs", "group": "gs", "name": "VHS Tape",
        "label": "VHS", "sub": "TAPE", "tag_left": "VHS", "icon": "tv",
        "accent": "#FB923C", "accent2": "#EF4444", "tier": "silver",
        "pattern": r"(?i)\b(?:vhs[\s._-]?rip|vhs)\b",
    },
    {
        "id": "src-hc", "group": "gs", "name": "Hardcoded Sub",
        "label": "HC SUB", "sub": "BURN-IN", "tag_left": "WARN", "icon": "warn",
        "accent": "#F59E0B", "accent2": "#EF4444", "tier": "warn",
        "pattern": r"(?i)(?:\bhc[\s._-]?hdrip\b|\bhard[\s._-]?sub(?:bed)?\b|\bhc[\s._-]?rip\b|硬字幕)",
    },
    {
        "id": "src-scr", "group": "gs", "name": "Screener",
        "label": "SCR", "sub": "SCREENER", "tag_left": "WARN", "icon": "warn",
        "accent": "#FB7185", "accent2": "#E11D48", "tier": "warn",
        "pattern": r"(?i)\b(?:dvd[\s._-]?scr|bd[\s._-]?scr|screener|web[\s._-]?scr)\b",
    },
    {
        "id": "src-tc", "group": "gs", "name": "Telecine",
        "label": "TC", "sub": "TELECINE", "tag_left": "WARN", "icon": "warn",
        "accent": "#FB7185", "accent2": "#E11D48", "tier": "warn",
        "pattern": r"(?i)\b(?:hd[\s._-]?tc|telecine)\b",
    },
    {
        "id": "src-ts", "group": "gs", "name": "Telesync",
        "label": "TS", "sub": "TELESYNC", "tag_left": "WARN", "icon": "warn",
        "accent": "#FB7185", "accent2": "#E11D48", "tier": "warn",
        "pattern": r"(?i)\b(?:hd[\s._-]?ts|telesync)\b",
    },
    {
        "id": "src-cam", "group": "gs", "name": "CAM / HDCAM",
        "label": "CAM", "sub": "HDCAM", "tag_left": "WARN", "icon": "warn",
        "accent": "#FB7185", "accent2": "#BE123C", "tier": "warn",
        "pattern": r"(?i)\b(?:hd[\s._-]?cam|cam[\s._-]?rip|cam)\b",
    },

    # =========================================================================
    # 3. BLU-RAY DISC CAPACITY (4)
    # =========================================================================
    {
        "id": "disc-bd100", "group": "gdisc", "name": "BD-100 Triple Layer",
        "label": "BD100", "sub": "100GB", "tag_left": "DISC", "icon": "disc",
        "accent": "#F5C451", "accent2": "#38BDF8", "tier": "gold",
        "pattern": r"(?i)\bbd[\s._-]?100\b",
    },
    {
        "id": "disc-bd66", "group": "gdisc", "name": "BD-66 Dual Layer UHD",
        "label": "BD66", "sub": "66GB", "tag_left": "DISC", "icon": "disc",
        "accent": "#38BDF8", "accent2": "#6366F1", "tier": "accent",
        "pattern": r"(?i)\bbd[\s._-]?66\b",
    },
    {
        "id": "disc-bd50", "group": "gdisc", "name": "BD-50 Dual Layer",
        "label": "BD50", "sub": "50GB", "tag_left": "DISC", "icon": "disc",
        "accent": "#60A5FA", "accent2": "#2563EB", "tier": "accent",
        "pattern": r"(?i)\bbd[\s._-]?50\b",
    },
    {
        "id": "disc-bd25", "group": "gdisc", "name": "BD-25 Single Layer",
        "label": "BD25", "sub": "25GB", "tag_left": "DISC", "icon": "disc",
        "accent": "#94A3B8", "accent2": "#38BDF8", "tier": "silver",
        "pattern": r"(?i)\bbd[\s._-]?25\b",
    },

    # =========================================================================
    # 4. DYNAMIC RANGE & 3D (14)
    # =========================================================================
    {
        "id": "vis-dv-hdr10p", "group": "gv", "name": "Dolby Vision + HDR10+",
        "label": "DV · HDR10+", "sub": "HYBRID", "tag_left": "DV+", "icon": "dolby",
        "accent": "#C084FC", "accent2": "#FBBF24", "tier": "prism",
        "pattern": r"(?i)(?:\bdoviwith(?:el)?hdr10plus\b|^(?=[\s\S]*(?:\bdolby[\s._-]?vision\b|\bdovi\b|\bdbv\b|\bdv\b(?!d|[\s._-]?rip)|杜比视界))(?=[\s\S]*(?:hdr[\s._-]?10[\s._-]*(?:\+|plus))))",
    },
    {
        "id": "vis-dv-hdr10", "group": "gv", "name": "Dolby Vision + HDR10",
        "label": "DV · HDR10", "sub": "HYBRID", "tag_left": "DV", "icon": "dolby",
        "accent": "#C084FC", "accent2": "#FB923C", "tier": "prism",
        "pattern": r"(?i)(?:\bdoviwith(?:el)?hdr10\b(?!plus)|^(?=[\s\S]*(?:\bdolby[\s._-]?vision\b|\bdovi\b|\bdbv\b|\bdv\b(?!d|[\s._-]?rip)|杜比视界))(?=[\s\S]*\bhdr(?:10)?\b)(?![\s\S]*hdr[\s._-]?10[\s._-]*(?:\+|plus)))",
    },
    {
        "id": "vis-dv", "group": "gv", "name": "Dolby Vision",
        "label": "DOLBY VISION", "sub": "", "tag_left": "DV", "icon": "dolby",
        "accent": "#C084FC", "accent2": "#818CF8", "tier": "prism",
        "pattern": r"(?i)^" + _NO_HDR10_OR_HDR + r"(?![\s\S]*\bdoviwith(?:el)?hdr10)[\s\S]*(?:\bdolby[\s._-]?vision\b|\bdovi(?:with(?:el|hlg|sdr))?\b|\bdbv\b|\bdv\b(?![\s._-]*(?:rip|d))|杜比视界)",
    },
    {
        "id": "vis-hdr10p-adapt", "group": "gv", "name": "HDR10+ Adaptive",
        "label": "HDR10+", "sub": "ADAPTIVE", "tag_left": "HDR+", "icon": "prism",
        "accent": "#FB923C", "accent2": "#EC4899", "tier": "prism",
        "pattern": r"(?i)^" + _NO_DV + r"[\s\S]*hdr[\s._-]?10[\s._-]*(?:\+|plus)[\s._-]*adaptive\b",
    },
    {
        "id": "vis-hdr10p", "group": "gv", "name": "HDR10+",
        "label": "HDR10+", "sub": "", "tag_left": "HDR+", "icon": "prism",
        "accent": "#FB923C", "accent2": "#F43F5E", "tier": "prism",
        "pattern": r"(?i)^" + _NO_DV + r"(?![\s\S]*hdr[\s._-]?10[\s._-]*(?:\+|plus)[\s._-]*adaptive)[\s\S]*(?:\bhdr[\s._-]?10[\s._-]*(?:\+|plus\b)|hdr10\+)",
    },
    {
        "id": "vis-hdr-vivid", "group": "gv", "name": "HDR Vivid 菁彩HDR",
        "label": "HDR VIVID", "sub": "菁彩", "tag_left": "VIVID", "icon": "prism",
        "accent": "#F472B6", "accent2": "#FBBF24", "tier": "prism",
        "pattern": r"(?i)^" + _NO_DV + r"[\s\S]*(?:\bhdr[\s._-]?vivid\b|\bcuva[\s._-]?hdr\b|菁彩[\s._-]?hdr|菁彩视界)",
    },
    {
        "id": "vis-hdr10", "group": "gv", "name": "HDR10",
        "label": "HDR10", "sub": "", "tag_left": "HDR", "icon": "prism",
        "accent": "#F59E0B", "accent2": "#F97316", "tier": "accent",
        "pattern": r"(?i)^" + _NO_DV + r"(?![\s\S]*(?:hdr[\s._-]?10[\s._-]*(?:\+|plus)|\bhdr[\s._-]?vivid\b|菁彩))[\s\S]*\bhdr[\s._-]?10\b(?![\s._-]*(?:\+|plus))",
    },
    {
        "id": "vis-hlg", "group": "gv", "name": "HLG HDR",
        "label": "HLG", "sub": "HDR", "tag_left": "HLG", "icon": "prism",
        "accent": "#34D399", "accent2": "#38BDF8", "tier": "accent",
        "pattern": r"(?i)^" + _NO_DV + r"(?![\s\S]*(?:\bhdr[\s._-]?10|\bhdr[\s._-]?vivid\b))[\s\S]*\bhlg\b",
    },
    {
        "id": "vis-hdr", "group": "gv", "name": "HDR",
        "label": "HDR", "sub": "", "tag_left": "HDR", "icon": "prism",
        "accent": "#FBBF24", "accent2": "#F59E0B", "tier": "accent",
        "pattern": r"(?i)^" + _NO_DV + r"(?![\s\S]*(?:\bhdr[\s._-]?10|\bhdr[\s._-]?vivid\b|菁彩|\bhlg\b))[\s\S]*\b(?:hdr|pq10)\b(?!ip)",
    },
    {
        "id": "vis-ai", "group": "gv", "name": "AI 4K Upscale",
        "label": "AI UPSCALE", "sub": "4K", "tag_left": "AI", "icon": "star",
        "accent": "#A78BFA", "accent2": "#22D3EE", "tier": "prism",
        "pattern": r"(?i)^" + _NO_DV + _NO_HDR_ANY + r"[\s\S]*(?:\bai[\s._-]*(?:upscale|enhanced|4k|remaster)\b|ai修复|ai超分)",
    },
    {
        "id": "vis-3d-hsbs", "group": "gv", "name": "3D Half-SBS",
        "label": "3D HSBS", "sub": "SIDE-BY-SIDE", "tag_left": "3D", "icon": "cube3d",
        "accent": "#22D3EE", "accent2": "#F43F5E", "tier": "prism",
        "pattern": r"(?i)^" + _NO_DV + _NO_HDR_ANY + r"[\s\S]*\b(?:h[\s._-]?sbs|half[\s._-]?sbs|sbs[\s._-]?3d|3d[\s._-]?sbs)\b",
    },
    {
        "id": "vis-3d-hou", "group": "gv", "name": "3D Half-OU",
        "label": "3D HOU", "sub": "OVER-UNDER", "tag_left": "3D", "icon": "cube3d",
        "accent": "#38BDF8", "accent2": "#FB7185", "tier": "prism",
        "pattern": r"(?i)^" + _NO_DV + _NO_HDR_ANY + r"[\s\S]*\b(?:h[\s._-]?ou|half[\s._-]?ou|h[\s._-]?tab|3d[\s._-]?ou)\b",
    },
    {
        "id": "vis-3d", "group": "gv", "name": "3D MVC Stereo",
        "label": "3D", "sub": "MVC", "tag_left": "3D", "icon": "cube3d",
        "accent": "#22D3EE", "accent2": "#F43F5E", "tier": "prism",
        "pattern": r"(?i)^" + _NO_DV + _NO_HDR_ANY + r"(?![\s\S]*\b(?:h[\s._-]?sbs|half[\s._-]?sbs|sbs|h[\s._-]?ou|half[\s._-]?ou|h[\s._-]?tab)\b)[\s\S]*\b(?:3d|mvc[\s._-]?3d|bluray[\s._-]?3d)\b",
    },
    {
        "id": "vis-sdr", "group": "gv", "name": "SDR",
        "label": "SDR", "sub": "", "tag_left": "SDR", "icon": "prism",
        "accent": "#94A3B8", "accent2": "#64748B", "tier": "silver",
        "pattern": r"(?i)^" + _NO_DV + _NO_HDR_ANY + r"[\s\S]*\bsdr\b",
    },

    # =========================================================================
    # 5. DOLBY VISION PROFILE (8)
    # =========================================================================
    {
        "id": "dv-p7-fel", "group": "gdv", "name": "Dolby Vision P7 FEL",
        "label": "DV P7 FEL", "sub": "DUAL LAYER", "tag_left": "P7", "icon": "dolby",
        "accent": "#E879F9", "accent2": "#F5C451", "tier": "gold",
        "pattern": r"(?i)(?:(?:p|profile)[\s._-]?0?7[\s._-]*fel|\bfel[\s._-]*(?:p|profile)?0?7\b|\bdv[\s._-]*fel\b|\bfel\b(?=[\s\S]*(?:dv|dovi|dolby|p7|profile[\s._-]?7)))",
    },
    {
        "id": "dv-p7-mel", "group": "gdv", "name": "Dolby Vision P7 MEL",
        "label": "DV P7 MEL", "sub": "DUAL LAYER", "tag_left": "P7", "icon": "dolby",
        "accent": "#C084FC", "accent2": "#A855F7", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*\bfel\b)[\s\S]*(?:(?:p|profile)[\s._-]?0?7[\s._-]*mel|\bmel[\s._-]*(?:p|profile)?0?7\b|\bdv[\s._-]*mel\b|\bmel\b(?=[\s\S]*(?:dv|dovi|dolby|p7|profile[\s._-]?7)))",
    },
    {
        "id": "dv-p7", "group": "gdv", "name": "Dolby Vision Profile 7",
        "label": "DV P7", "sub": "PROFILE 7", "tag_left": "P7", "icon": "dolby",
        "accent": "#C084FC", "accent2": "#818CF8", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*\b(?:fel|mel)\b)[\s\S]*(?:dvhe\.07|dvh1\.07|\b(?:dv|dovi|dbv)?[\s._-]*(?:profile[\s:_ -]*0?7|p[\s._-]?0?7)\b)",
    },
    {
        "id": "dv-p81", "group": "gdv", "name": "Dolby Vision Profile 8.1",
        "label": "DV P8.1", "sub": "HDR10 BASE", "tag_left": "P8.1", "icon": "dolby",
        "accent": "#A78BFA", "accent2": "#6366F1", "tier": "accent",
        "pattern": r"(?i)(?:dvhe\.08\.01|dvh1\.08\.01|\b(?:dv|dovi|dbv)?[\s._-]*(?:profile[\s:_ -]*0?8\.1|p[\s._-]?0?8\.1)\b)",
    },
    {
        "id": "dv-p84", "group": "gdv", "name": "Dolby Vision Profile 8.4",
        "label": "DV P8.4", "sub": "HLG BASE", "tag_left": "P8.4", "icon": "dolby",
        "accent": "#818CF8", "accent2": "#34D399", "tier": "accent",
        "pattern": r"(?i)(?:dvhe\.08\.04|dvh1\.08\.04|\b(?:dv|dovi|dbv)?[\s._-]*(?:profile[\s:_ -]*0?8\.4|p[\s._-]?0?8\.4)\b)",
    },
    {
        "id": "dv-p8", "group": "gdv", "name": "Dolby Vision Profile 8",
        "label": "DV P8", "sub": "PROFILE 8", "tag_left": "P8", "icon": "dolby",
        "accent": "#A78BFA", "accent2": "#6366F1", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*(?:0?8\.[14]|08\.0[14]))[\s\S]*(?:dvhe\.08|dvh1\.08|\b(?:dv|dovi|dbv)?[\s._-]*(?:profile[\s:_ -]*0?8|p[\s._-]?0?8)\b(?![.\d]))",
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
    # 6. VIDEO CODEC (12)
    # =========================================================================
    {
        "id": "vc-vvc", "group": "gvc", "name": "VVC / H.266",
        "label": "VVC", "sub": "H.266", "tag_left": "H.266", "icon": "chip",
        "accent": "#22D3EE", "accent2": "#C084FC", "tier": "gold",
        "pattern": r"(?i)(?:\bvvc\b|\b[hx][\s._-]?266\b|\bvvc1\b)",
    },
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
        "id": "vc-vp8", "group": "gvc", "name": "VP8",
        "label": "VP8", "sub": "", "tag_left": "CODEC", "icon": "chip",
        "accent": "#60A5FA", "accent2": "#38BDF8", "tier": "silver",
        "pattern": r"(?i)\b(?:vp8|vp08)\b",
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
        "id": "vc-mpeg4", "group": "gvc", "name": "MPEG-4",
        "label": "MPEG-4", "sub": "", "tag_left": "CODEC", "icon": "chip",
        "accent": "#94A3B8", "accent2": "#64748B", "tier": "silver",
        "pattern": r"(?i)\b(?:mpeg[\s._-]?4|mp4v)\b",
    },
    {
        "id": "vc-mpeg2", "group": "gvc", "name": "MPEG-2",
        "label": "MPEG-2", "sub": "", "tag_left": "CODEC", "icon": "chip",
        "accent": "#94A3B8", "accent2": "#64748B", "tier": "silver",
        "pattern": r"(?i)\b(?:mpeg[\s._-]?2|mpeg2(?:video)?|h\.?262)\b",
    },
    {
        "id": "vc-xvid", "group": "gvc", "name": "XviD / DivX",
        "label": "XVID", "sub": "", "tag_left": "CODEC", "icon": "chip",
        "accent": "#78716C", "accent2": "#57534E", "tier": "silver",
        "pattern": r"(?i)\b(?:xvid|divx)\b",
    },
    {
        "id": "vc-wmv", "group": "gvc", "name": "WMV",
        "label": "WMV", "sub": "", "tag_left": "CODEC", "icon": "chip",
        "accent": "#78716C", "accent2": "#57534E", "tier": "silver",
        "pattern": r"(?i)\bwmv[1-9]?\b",
    },

    # =========================================================================
    # 6B. CONTAINER FORMATS (10 — MKV / MP4 / M2TS / ISO / MOV / TS / WEBM / AVI / FLV / STRM)
    # =========================================================================
    {
        "id": "ctn-mkv", "group": "gctn", "name": "MKV",
        "label": "MKV", "sub": "MATROSKA", "tag_left": "FMT", "icon": "file",
        "accent": "#38BDF8", "accent2": "#0EA5E9", "tier": "accent",
        "pattern": r"(?i)(?:\.mkv\b|\b(?:mkv|matroska)\b)",
    },
    {
        "id": "ctn-mp4", "group": "gctn", "name": "MP4",
        "label": "MP4", "sub": "MPEG-4", "tag_left": "FMT", "icon": "file",
        "accent": "#60A5FA", "accent2": "#3B82F6", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*\b(?:mkv|matroska|m2ts|iso)\b)[\s\S]*(?:\.(?:mp4|m4v)\b|\b(?:mp4|m4v)\b)",
    },
    {
        "id": "ctn-m2ts", "group": "gctn", "name": "M2TS",
        "label": "M2TS", "sub": "BD STREAM", "tag_left": "FMT", "icon": "disc",
        "accent": "#818CF8", "accent2": "#38BDF8", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*\b(?:mkv|matroska|mp4|m4v)\b)[\s\S]*(?:\.(?:m2ts|mts)\b|\b(?:m2ts|mts)\b)",
    },
    {
        "id": "ctn-iso", "group": "gctn", "name": "ISO Disc Image",
        "label": "ISO", "sub": "DISC", "tag_left": "FMT", "icon": "disc",
        "accent": "#F5C451", "accent2": "#60A5FA", "tier": "gold",
        "pattern": r"(?i)^(?![\s\S]*\b(?:mkv|matroska|mp4|m4v|m2ts)\b)[\s\S]*(?:\.iso\b|\b(?:bd|uhd|dvd)[\s._-]?iso\b|\biso\b(?![\s._-]?\d))",
    },
    {
        "id": "ctn-mov", "group": "gctn", "name": "MOV QuickTime",
        "label": "MOV", "sub": "QUICKTIME", "tag_left": "FMT", "icon": "file",
        "accent": "#E2E8F0", "accent2": "#38BDF8", "tier": "silver",
        "pattern": r"(?i)^(?![\s\S]*\b(?:mkv|matroska|mp4|m4v|m2ts|iso)\b)[\s\S]*(?:\.mov\b|\b(?:mov|quicktime)\b)",
    },
    {
        "id": "ctn-ts", "group": "gctn", "name": "MPEG-TS",
        "label": "TS", "sub": "MPEG-TS", "tag_left": "FMT", "icon": "file",
        "accent": "#34D399", "accent2": "#0EA5E9", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*\b(?:mkv|matroska|mp4|m4v|m2ts|iso|mov|webm|avi|flv|strm|telesync|hd[\s._-]?ts)\b)[\s\S]*(?:\.ts\b|\bmpeg[\s._-]?ts\b|\btransport[\s._-]?stream\b|\bts\b)",
    },
    {
        "id": "ctn-webm", "group": "gctn", "name": "WebM",
        "label": "WEBM", "sub": "WEB", "tag_left": "FMT", "icon": "web",
        "accent": "#2DD4BF", "accent2": "#10B981", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*\b(?:mkv|matroska|mp4|m4v|m2ts|iso|mov)\b)[\s\S]*(?:\.webm\b|\bwebm\b)",
    },
    {
        "id": "ctn-avi", "group": "gctn", "name": "AVI",
        "label": "AVI", "sub": "LEGACY", "tag_left": "FMT", "icon": "file",
        "accent": "#94A3B8", "accent2": "#64748B", "tier": "silver",
        "pattern": r"(?i)^(?![\s\S]*\b(?:mkv|matroska|mp4|m4v|m2ts|iso|mov|webm)\b)[\s\S]*(?:\.avi\b|\bavi\b)",
    },
    {
        "id": "ctn-flv", "group": "gctn", "name": "FLV",
        "label": "FLV", "sub": "STREAM", "tag_left": "FMT", "icon": "file",
        "accent": "#FB923C", "accent2": "#F97316", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*\b(?:mkv|matroska|mp4|m4v|m2ts|iso|mov|webm|avi)\b)[\s\S]*(?:\.flv\b|\bflv\b)",
    },
    {
        "id": "ctn-strm", "group": "gctn", "name": "STRM Cloud",
        "label": "STRM", "sub": "CLOUD", "tag_left": "FMT", "icon": "web",
        "accent": "#A78BFA", "accent2": "#38BDF8", "tier": "prism",
        "pattern": r"(?i)^(?![\s\S]*\b(?:mkv|matroska|mp4|m4v|m2ts|iso|mov|webm|avi|flv)\b)[\s\S]*(?:\.strm\b|\bstrm\b)",
    },

    # =========================================================================
    # 7. BIT DEPTH (3)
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
        "pattern": r"(?i)^(?![\s\S]*(?:\b12[\s._-]?bit\b|\bhi12p\b))[\s\S]*(?:\b10[\s._-]?bit\b|\bhi10p\b|\bmain10\b)",
    },
    {
        "id": "bd-8bit", "group": "gbd", "name": "8-Bit Color",
        "label": "8-BIT", "sub": "", "tag_left": "COLOR", "icon": "bit",
        "accent": "#94A3B8", "accent2": "#64748B", "tier": "silver",
        "pattern": r"(?i)^(?![\s\S]*(?:\b12[\s._-]?bit\b|\b10[\s._-]?bit\b|\bhi10p\b))[\s\S]*\b8[\s._-]?bit\b",
    },

    # =========================================================================
    # 8. COLOR SPACE & CHROMA SUBSAMPLING (5)
    # =========================================================================
    {
        "id": "cs-bt2020", "group": "gcs", "name": "BT.2020 Wide Gamut",
        "label": "BT.2020", "sub": "WCG", "tag_left": "GAMUT", "icon": "prism",
        "accent": "#FB923C", "accent2": "#C084FC", "tier": "prism",
        "pattern": r"(?i)\b(?:bt[\s._-]?2020|rec[\s._-]?2020)\b",
    },
    {
        "id": "cs-dcip3", "group": "gcs", "name": "DCI-P3 Cinema Gamut",
        "label": "DCI-P3", "sub": "CINEMA", "tag_left": "GAMUT", "icon": "prism",
        "accent": "#F5C451", "accent2": "#FB7185", "tier": "gold",
        "pattern": r"(?i)\b(?:dci[\s._-]?p3|display[\s._-]?p3)\b",
    },
    {
        "id": "cs-bt709", "group": "gcs", "name": "BT.709 Broadcast",
        "label": "BT.709", "sub": "HD", "tag_left": "GAMUT", "icon": "prism",
        "accent": "#94A3B8", "accent2": "#64748B", "tier": "silver",
        "pattern": r"(?i)\b(?:bt[\s._-]?709|rec[\s._-]?709)\b",
    },
    {
        "id": "cs-444", "group": "gcs", "name": "4:4:4 Full Chroma",
        "label": "4:4:4", "sub": "CHROMA", "tag_left": "RAW", "icon": "bit",
        "accent": "#F5C451", "accent2": "#34D399", "tier": "gold",
        "pattern": r"(?i)\b(?:4:4:4|yuv444p?\d*)\b",
    },
    {
        "id": "cs-422", "group": "gcs", "name": "4:2:2 Studio Chroma",
        "label": "4:2:2", "sub": "CHROMA", "tag_left": "PRO", "icon": "bit",
        "accent": "#2DD4BF", "accent2": "#38BDF8", "tier": "accent",
        "pattern": r"(?i)\b(?:4:2:2|yuv422p?\d*)\b",
    },

    # =========================================================================
    # 9. AUDIO CODEC (29)
    # =========================================================================
    {
        "id": "aud-atmos-thd", "group": "ga", "name": "Dolby Atmos · TrueHD",
        "label": "ATMOS", "sub": "TRUEHD", "tag_left": "ATMOS", "icon": "dolby",
        "accent": "#38BDF8", "accent2": "#818CF8", "tier": "gold",
        "pattern": r"(?i)^(?=[\s\S]*\batmos\b)(?=[\s\S]*\btrue[\s._-]?hd\b)",
    },
    {
        "id": "aud-atmos-ddp", "group": "ga", "name": "Dolby Atmos · DD+",
        "label": "ATMOS", "sub": "DD+", "tag_left": "ATMOS", "icon": "dolby",
        "accent": "#60A5FA", "accent2": "#818CF8", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*\btrue[\s._-]?hd\b)(?=[\s\S]*\batmos\b)(?=[\s\S]*" + _DDP_CORE + r")",
    },
    {
        "id": "aud-atmos", "group": "ga", "name": "Dolby Atmos",
        "label": "DOLBY ATMOS", "sub": "", "tag_left": "ATMOS", "icon": "dolby",
        "accent": "#60A5FA", "accent2": "#38BDF8", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*\btrue[\s._-]?hd\b)(?![\s\S]*" + _DDP_CORE + r")[\s\S]*(?:\bdolby[\s._-]?atmos\b|\batmos\b|杜比全景声)",
    },
    {
        "id": "aud-auro3d", "group": "ga", "name": "Auro-3D",
        "label": "AURO-3D", "sub": "SPATIAL", "tag_left": "AURO", "icon": "wave",
        "accent": "#F5C451", "accent2": "#E11D48", "tier": "gold",
        "pattern": r"(?i)\bauro[\s._-]?3d\b",
    },
    {
        "id": "aud-dtsx-ma", "group": "ga", "name": "DTS:X · Master Audio",
        "label": "DTS:X", "sub": "MA", "tag_left": "DTS:X", "icon": "dts",
        "accent": "#FB923C", "accent2": "#F5C451", "tier": "gold",
        "pattern": r"(?i)^(?=[\s\S]*\bdts[\s.:_-]?x\b)(?=[\s\S]*(?:\bdts[\s._-]?hd[\s._-]*(?:ma|master[\s._-]?audio)\b|\bma\b|\bmaster[\s._-]?audio\b))",
    },
    {
        "id": "aud-dtsx", "group": "ga", "name": "DTS:X",
        "label": "DTS:X", "sub": "", "tag_left": "DTS", "icon": "dts",
        "accent": "#FB923C", "accent2": "#F59E0B", "tier": "gold",
        "pattern": r"(?i)^(?![\s\S]*(?:\bdts[\s._-]?hd[\s._-]*(?:ma|master[\s._-]?audio)\b|\bmaster[\s._-]?audio\b))[\s\S]*\bdts[\s.:_-]?x\b",
    },
    {
        "id": "aud-truehd", "group": "ga", "name": "Dolby TrueHD",
        "label": "TRUEHD", "sub": "LOSSLESS", "tag_left": "DOLBY", "icon": "dolby",
        "accent": "#38BDF8", "accent2": "#0EA5E9", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*\batmos\b)[\s\S]*\btrue[\s._-]?hd\b",
    },
    {
        "id": "aud-dtshd-ma", "group": "ga", "name": "DTS-HD Master Audio",
        "label": "DTS-HD MA", "sub": "MASTER", "tag_left": "DTS", "icon": "dts",
        "accent": "#F97316", "accent2": "#FB923C", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*\bdts[\s.:_-]?x\b)[\s\S]*(?:\bdts[\s._-]?hd[\s._-]*(?:ma|master[\s._-]?audio)\b|\bdts[\s._-]?ma\b)",
    },
    {
        "id": "aud-dtshd-hra", "group": "ga", "name": "DTS-HD HRA",
        "label": "DTS-HD HRA", "sub": "HI-RES", "tag_left": "DTS", "icon": "dts",
        "accent": "#FB923C", "accent2": "#EA580C", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*\bdts[\s.:_-]?x\b)(?![\s\S]*\bdts[\s._-]?(?:hd[\s._-]*)?(?:ma|master[\s._-]?audio)\b)[\s\S]*\bdts[\s._-]?hd[\s._-]*(?:hra|hr|high[\s._-]?res)\b",
    },
    {
        "id": "aud-dtshd", "group": "ga", "name": "DTS-HD",
        "label": "DTS-HD", "sub": "", "tag_left": "DTS", "icon": "dts",
        "accent": "#F59E0B", "accent2": "#D97706", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*\bdts[\s.:_-]?x\b)(?![\s\S]*\bdts[\s._-]?hd[\s._-]*(?:ma|master[\s._-]?audio|hra|hr|high[\s._-]?res)\b)[\s\S]*\bdts[\s._-]?hd\b",
    },
    {
        "id": "aud-dts-9624", "group": "ga", "name": "DTS 96/24",
        "label": "DTS 96/24", "sub": "HI-RES", "tag_left": "DTS", "icon": "dts",
        "accent": "#FBBF24", "accent2": "#EA580C", "tier": "accent",
        "pattern": r"(?i)\bdts[\s._-]?96[\s/_-]?24\b",
    },
    {
        "id": "aud-dts-neo", "group": "ga", "name": "DTS Neo:X",
        "label": "DTS NEO:X", "sub": "", "tag_left": "DTS", "icon": "dts",
        "accent": "#FB923C", "accent2": "#B45309", "tier": "accent",
        "pattern": r"(?i)\bdts[\s._-]?neo(?:[\s.:_-]?[x6])?\b",
    },
    {
        "id": "aud-dts-es", "group": "ga", "name": "DTS-ES",
        "label": "DTS-ES", "sub": "", "tag_left": "DTS", "icon": "dts",
        "accent": "#F59E0B", "accent2": "#B45309", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*\bdts[\s.:_-]?(?:x|hd)\b)[\s\S]*\bdts[\s._-]?es\b",
    },
    {
        "id": "aud-dts", "group": "ga", "name": "DTS",
        "label": "DTS", "sub": "", "tag_left": "DTS", "icon": "dts",
        "accent": "#EA580C", "accent2": "#C2410C", "tier": "accent",
        "pattern": r"(?i)^" + _NO_DTS_HI + r"[\s\S]*\b(?:dts|dca)\b",
    },
    {
        "id": "aud-ac4", "group": "ga", "name": "Dolby AC-4",
        "label": "DOLBY AC-4", "sub": "NEXT-GEN", "tag_left": "DOLBY", "icon": "dolby",
        "accent": "#38BDF8", "accent2": "#A855F7", "tier": "accent",
        "pattern": r"(?i)^" + _NO_ATMOS_THD + r"[\s\S]*\b(?:dolby[\s._-]?)?ac[\s._-]?4\b",
    },
    {
        "id": "aud-ddp", "group": "ga", "name": "Dolby Digital Plus",
        "label": "DD+", "sub": "EAC3", "tag_left": "DOLBY", "icon": "dolby",
        "accent": "#818CF8", "accent2": "#6366F1", "tier": "accent",
        "pattern": r"(?i)^" + _NO_ATMOS_THD + r"[\s\S]*" + _DDP_CORE,
    },
    {
        "id": "aud-dd-ex", "group": "ga", "name": "Dolby Digital EX",
        "label": "DD-EX", "sub": "6.1", "tag_left": "DOLBY", "icon": "dolby",
        "accent": "#94A3B8", "accent2": "#818CF8", "tier": "silver",
        "pattern": r"(?i)^" + _NO_ATMOS_THD + r"[\s\S]*\b(?:dd[\s._-]?ex|dolby[\s._-]?digital[\s._-]?ex)\b",
    },
    {
        "id": "aud-dd", "group": "ga", "name": "Dolby Digital",
        "label": "DD", "sub": "AC-3", "tag_left": "DOLBY", "icon": "dolby",
        "accent": "#94A3B8", "accent2": "#60A5FA", "tier": "silver",
        "pattern": r"(?i)^" + _NO_ATMOS_THD + r"(?![\s\S]*" + _DDP_CORE + r")(?![\s\S]*\b(?:dd[\s._-]?ex|dolby[\s._-]?digital[\s._-]?ex)\b)[\s\S]*(?:\bdolby[\s._-]?digital\b(?![\s._-]*(?:plus|\+|ex))|\bac[\s._-]?3(?:[\s._-]*(?:5\.1|2\.0|1\.0))?\b|\bdd(?:[\s._-]*(?:5\.1|2\.0|1\.0))?\b(?!\+))",
    },
    {
        "id": "aud-vivid", "group": "ga", "name": "Audio Vivid 菁彩声",
        "label": "AUDIO VIVID", "sub": "菁彩声", "tag_left": "VIVID", "icon": "wave",
        "accent": "#F472B6", "accent2": "#C084FC", "tier": "prism",
        "pattern": r"(?i)(?:\baudio[\s._-]?vivid\b|菁彩声)",
    },
    {
        "id": "aud-dsd", "group": "ga", "name": "DSD / SACD",
        "label": "DSD", "sub": "SACD", "tag_left": "HI-RES", "icon": "wave",
        "accent": "#F5C451", "accent2": "#F97316", "tier": "gold",
        "pattern": r"(?i)\b(?:dsd(?:64|128|256|512)?|sacd)\b",
    },
    {
        "id": "aud-lpcm", "group": "ga", "name": "LPCM",
        "label": "LPCM", "sub": "RAW", "tag_left": "HI-RES", "icon": "wave",
        "accent": "#FDE047", "accent2": "#F59E0B", "tier": "gold",
        "pattern": r"(?i)\b(?:l?pcm(?:_(?:s\d+[lb]e|f\d+[lb]e|bluray|dvd))?)\b",
    },
    {
        "id": "aud-flac", "group": "ga", "name": "FLAC",
        "label": "FLAC", "sub": "LOSSLESS", "tag_left": "HI-RES", "icon": "wave",
        "accent": "#FDE047", "accent2": "#FBBF24", "tier": "gold",
        "pattern": r"(?i)\bflac\b",
    },
    {
        "id": "aud-alac", "group": "ga", "name": "Apple Lossless ALAC",
        "label": "ALAC", "sub": "LOSSLESS", "tag_left": "APPLE", "icon": "wave",
        "accent": "#F8FAFC", "accent2": "#F472B6", "tier": "silver",
        "pattern": r"(?i)\b(?:alac|apple[\s._-]?lossless)\b",
    },
    {
        "id": "aud-ape", "group": "ga", "name": "APE Lossless",
        "label": "APE", "sub": "LOSSLESS", "tag_left": "HI-RES", "icon": "wave",
        "accent": "#FBBF24", "accent2": "#D97706", "tier": "accent",
        "pattern": r"(?i)\b(?:ape[\s._-]?audio|monkey'?s?[\s._-]?audio)\b",
    },
    {
        "id": "aud-wav", "group": "ga", "name": "WAV Audio",
        "label": "WAV", "sub": "STUDIO", "tag_left": "AUDIO", "icon": "wave",
        "accent": "#E2E8F0", "accent2": "#38BDF8", "tier": "silver",
        "pattern": r"(?i)\bwav\b",
    },
    {
        "id": "aud-opus", "group": "ga", "name": "OPUS",
        "label": "OPUS", "sub": "", "tag_left": "AUDIO", "icon": "wave",
        "accent": "#2DD4BF", "accent2": "#06B6D4", "tier": "accent",
        "pattern": r"(?i)\bopus\b",
    },
    {
        "id": "aud-heaac", "group": "ga", "name": "HE-AAC",
        "label": "HE-AAC", "sub": "", "tag_left": "AUDIO", "icon": "wave",
        "accent": "#67E8F9", "accent2": "#38BDF8", "tier": "accent",
        "pattern": r"(?i)\bhe[\s._-]?aac(?:[\s._-]?v?[12])?\b",
    },
    {
        "id": "aud-aac", "group": "ga", "name": "AAC",
        "label": "AAC", "sub": "", "tag_left": "AUDIO", "icon": "wave",
        "accent": "#94A3B8", "accent2": "#64748B", "tier": "silver",
        "pattern": r"(?i)^(?![\s\S]*\bhe[\s._-]?aac\b)[\s\S]*\baac(?:[\s._-]*(?:lc|latm|2\.0|5\.1))?\b",
    },
    {
        "id": "aud-ogg", "group": "ga", "name": "OGG Vorbis",
        "label": "VORBIS", "sub": "OGG", "tag_left": "AUDIO", "icon": "wave",
        "accent": "#A78BFA", "accent2": "#6366F1", "tier": "silver",
        "pattern": r"(?i)\b(?:vorbis|ogg)\b",
    },
    {
        "id": "aud-mp3", "group": "ga", "name": "MP3",
        "label": "MP3", "sub": "", "tag_left": "AUDIO", "icon": "wave",
        "accent": "#78716C", "accent2": "#57534E", "tier": "silver",
        "pattern": r"(?i)\bmp3\b",
    },

    # =========================================================================
    # 10. AUDIO CHANNELS (14)
    # =========================================================================
    {
        "id": "ch-916", "group": "gc", "name": "9.1.6 Spatial",
        "label": "9.1.6", "sub": "SPATIAL", "tag_left": "CH", "icon": "speaker",
        "accent": "#F5C451", "accent2": "#EC4899", "tier": "gold",
        "pattern": r"(?i)\b9\.1\.6\b",
    },
    {
        "id": "ch-914", "group": "gc", "name": "9.1.4 Spatial",
        "label": "9.1.4", "sub": "SPATIAL", "tag_left": "CH", "icon": "speaker",
        "accent": "#F5C451", "accent2": "#C084FC", "tier": "gold",
        "pattern": r"(?i)\b9\.1\.4\b",
    },
    {
        "id": "ch-714", "group": "gc", "name": "7.1.4 Spatial",
        "label": "7.1.4", "sub": "SPATIAL", "tag_left": "CH", "icon": "speaker",
        "accent": "#F5C451", "accent2": "#A855F7", "tier": "gold",
        "pattern": r"(?i)\b7\.1\.4\b",
    },
    {
        "id": "ch-712", "group": "gc", "name": "7.1.2 Spatial",
        "label": "7.1.2", "sub": "SPATIAL", "tag_left": "CH", "icon": "speaker",
        "accent": "#E2C07D", "accent2": "#818CF8", "tier": "accent",
        "pattern": r"(?i)\b7\.1\.2\b",
    },
    {
        "id": "ch-71", "group": "gc", "name": "7.1 Surround",
        "label": "7.1", "sub": "CH", "tag_left": "CH", "icon": "speaker",
        "accent": "#E2C07D", "accent2": "#F59E0B", "tier": "accent",
        "pattern": r"(?i)(?:(?:\b|[a-z+])7\.1\b(?!\.[24])|\b8ch\b)",
    },
    {
        "id": "ch-61", "group": "gc", "name": "6.1 Surround",
        "label": "6.1", "sub": "CH", "tag_left": "CH", "icon": "speaker",
        "accent": "#E2C07D", "accent2": "#D97706", "tier": "accent",
        "pattern": r"(?i)(?:\b6\.1\b|\b7ch\b)",
    },
    {
        "id": "ch-514", "group": "gc", "name": "5.1.4 Spatial",
        "label": "5.1.4", "sub": "SPATIAL", "tag_left": "CH", "icon": "speaker",
        "accent": "#E2C07D", "accent2": "#38BDF8", "tier": "accent",
        "pattern": r"(?i)\b5\.1\.4\b",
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
        "pattern": r"(?i)(?:(?:\b|[a-z+])5\.1\b(?!\.[24])|\b6ch\b)",
    },
    {
        "id": "ch-40", "group": "gc", "name": "4.0 Quad",
        "label": "4.0", "sub": "QUAD", "tag_left": "CH", "icon": "speaker",
        "accent": "#CBD5E1", "accent2": "#64748B", "tier": "silver",
        "pattern": r"(?i)(?:\b4\.0\b|\b4ch\b)",
    },
    {
        "id": "ch-31", "group": "gc", "name": "3.1 Channel",
        "label": "3.1", "sub": "CH", "tag_left": "CH", "icon": "speaker",
        "accent": "#94A3B8", "accent2": "#64748B", "tier": "silver",
        "pattern": r"(?i)\b3\.1\b",
    },
    {
        "id": "ch-21", "group": "gc", "name": "2.1 Stereo Sub",
        "label": "2.1", "sub": "CH", "tag_left": "CH", "icon": "speaker",
        "accent": "#94A3B8", "accent2": "#64748B", "tier": "silver",
        "pattern": r"(?i)\b2\.1\b",
    },
    {
        "id": "ch-20", "group": "gc", "name": "2.0 Stereo",
        "label": "2.0", "sub": "STEREO", "tag_left": "CH", "icon": "speaker",
        "accent": "#94A3B8", "accent2": "#64748B", "tier": "silver",
        "pattern": r"(?i)(?:(?:\b|[a-z+])2\.0\b|\bstereo\b|\b2ch\b)",
    },
    {
        "id": "ch-10", "group": "gc", "name": "1.0 Mono",
        "label": "1.0", "sub": "MONO", "tag_left": "CH", "icon": "speaker",
        "accent": "#78716C", "accent2": "#57534E", "tier": "silver",
        "pattern": r"(?i)(?:\b1\.0\b|\bmono\b|\b1ch\b)",
    },

    # =========================================================================
    # 11. FRAME RATE (9)
    # =========================================================================
    {
        "id": "fps-144", "group": "gfps", "name": "144 FPS",
        "label": "144", "sub": "FPS", "tag_left": "FPS", "icon": "fps",
        "accent": "#22D3EE", "accent2": "#F472B6", "tier": "gold",
        "pattern": r"(?i)\b144[\s._-]?(?:fps|hz)\b",
    },
    {
        "id": "fps-120", "group": "gfps", "name": "120 FPS",
        "label": "120", "sub": "FPS", "tag_left": "FPS", "icon": "fps",
        "accent": "#38BDF8", "accent2": "#C084FC", "tier": "gold",
        "pattern": r"(?i)(?:\b120(?:\.0+)?[\s._-]?(?:fps|hz)\b|120帧)",
    },
    {
        "id": "fps-90", "group": "gfps", "name": "90 FPS",
        "label": "90", "sub": "FPS", "tag_left": "FPS", "icon": "fps",
        "accent": "#38BDF8", "accent2": "#818CF8", "tier": "accent",
        "pattern": r"(?i)(?:\b90(?:\.0+)?[\s._-]?(?:fps|hz)\b|90帧)",
    },
    {
        "id": "fps-60", "group": "gfps", "name": "60 FPS",
        "label": "60", "sub": "FPS", "tag_left": "FPS", "icon": "fps",
        "accent": "#38BDF8", "accent2": "#22D3EE", "tier": "accent",
        "pattern": r"(?i)(?:\b(?:60(?:\.0+)?|59\.94\d*)[\s._-]?(?:fps|hz)\b|\bhfr\b|60帧)",
    },
    {
        "id": "fps-50", "group": "gfps", "name": "50 FPS",
        "label": "50", "sub": "FPS", "tag_left": "FPS", "icon": "fps",
        "accent": "#22D3EE", "accent2": "#0EA5E9", "tier": "accent",
        "pattern": r"(?i)(?:\b50(?:\.0+)?[\s._-]?(?:fps|hz)\b|50帧)",
    },
    {
        "id": "fps-48", "group": "gfps", "name": "48 FPS",
        "label": "48", "sub": "FPS", "tag_left": "FPS", "icon": "fps",
        "accent": "#67E8F9", "accent2": "#38BDF8", "tier": "accent",
        "pattern": r"(?i)(?:\b48(?:\.0+)?[\s._-]?(?:fps|hz)\b|48帧)",
    },
    {
        "id": "fps-30", "group": "gfps", "name": "30 FPS",
        "label": "30", "sub": "FPS", "tag_left": "FPS", "icon": "fps",
        "accent": "#94A3B8", "accent2": "#64748B", "tier": "silver",
        "pattern": r"(?i)(?:\b(?:30(?:\.0+)?|29\.97\d*)[\s._-]?(?:fps|hz)\b|30帧)",
    },
    {
        "id": "fps-25", "group": "gfps", "name": "25 FPS",
        "label": "25", "sub": "FPS", "tag_left": "FPS", "icon": "fps",
        "accent": "#94A3B8", "accent2": "#64748B", "tier": "silver",
        "pattern": r"(?i)(?:\b25(?:\.0+)?[\s._-]?(?:fps|hz)\b|25帧)",
    },
    {
        "id": "fps-24", "group": "gfps", "name": "24 FPS Cinema",
        "label": "24", "sub": "FPS", "tag_left": "FPS", "icon": "fps",
        "accent": "#CBD5E1", "accent2": "#94A3B8", "tier": "silver",
        "pattern": r"(?i)(?:\b(?:24(?:\.0+)?|23\.97\d*|23\.98\d*)[\s._-]?(?:fps|hz)\b|24帧)",
    },

    # =========================================================================
    # 12. EDITION & IMAX (18)
    # =========================================================================
    {
        "id": "ed-imax-e", "group": "ged", "name": "IMAX Enhanced",
        "label": "IMAX", "sub": "ENHANCED", "tag_left": "IMAX", "icon": "imax",
        "accent": "#3B82F6", "accent2": "#38BDF8", "tier": "gold",
        "pattern": r"(?i)(?:\bimax[\s._-]?enhanced\b|^(?![\s\S]*\bnon[\s._-]?imax\b)(?=[\s\S]*\b(?:dsnp|disney\+|bcore)\b)(?=[\s\S]*\bweb[\s._-]?(?:dl|rip)\b)(?=[\s\S]*\bimax\b))",
    },
    {
        "id": "ed-imax", "group": "ged", "name": "IMAX",
        "label": "IMAX", "sub": "", "tag_left": "IMAX", "icon": "imax",
        "accent": "#60A5FA", "accent2": "#2563EB", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*\bnon[\s._-]?imax\b)(?![\s\S]*\bimax[\s._-]?enhanced\b)(?![\s\S]*(?:\b(?:dsnp|disney\+|bcore)\b(?=[\s\S]*\bweb[\s._-]?(?:dl|rip)\b)))[\s\S]*\bimax\b",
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
        "id": "ed-film", "group": "ged", "name": "35mm / 70mm Film Scan",
        "label": "35MM FILM", "sub": "SCAN", "tag_left": "FILM", "icon": "star",
        "accent": "#F5C451", "accent2": "#D97706", "tier": "gold",
        "pattern": r"(?i)\b(?:35mm|70mm|16mm)[\s._-]?(?:scan|print|film)?\b",
    },
    {
        "id": "ed-seadex", "group": "ged", "name": "SeaDex Best Anime",
        "label": "SEADEX", "sub": "BEST", "tag_left": "ANIME", "icon": "star",
        "accent": "#22D3EE", "accent2": "#3B82F6", "tier": "gold",
        "pattern": r"(?i)\bseadex\b",
    },
    {
        "id": "ed-dircut", "group": "ged", "name": "Director's Cut",
        "label": "DIRECTOR'S CUT", "sub": "", "tag_left": "CUT", "icon": "star",
        "accent": "#FBBF24", "accent2": "#F59E0B", "tier": "accent",
        "pattern": r"(?i)(?:\bdirector'?s?[\s._-]?cut\b|导演剪辑版)",
    },
    {
        "id": "ed-finalcut", "group": "ged", "name": "Final Cut",
        "label": "FINAL CUT", "sub": "", "tag_left": "CUT", "icon": "star",
        "accent": "#F5C451", "accent2": "#F97316", "tier": "accent",
        "pattern": r"(?i)(?:\bfinal[\s._-]?cut\b|终剪版)",
    },
    {
        "id": "ed-extended", "group": "ged", "name": "Extended Edition",
        "label": "EXTENDED", "sub": "", "tag_left": "CUT", "icon": "star",
        "accent": "#F59E0B", "accent2": "#EA580C", "tier": "accent",
        "pattern": r"(?i)(?:\bextended(?:[\s._-]?(?:cut|edition))?\b|加长版)",
    },
    {
        "id": "ed-unrated", "group": "ged", "name": "Unrated Edition",
        "label": "UNRATED", "sub": "", "tag_left": "CUT", "icon": "star",
        "accent": "#FB7185", "accent2": "#F43F5E", "tier": "accent",
        "pattern": r"(?i)(?:\bunrated\b|未分级版)",
    },
    {
        "id": "ed-uncut", "group": "ged", "name": "Uncut Edition",
        "label": "UNCUT", "sub": "", "tag_left": "CUT", "icon": "star",
        "accent": "#F43F5E", "accent2": "#E11D48", "tier": "accent",
        "pattern": r"(?i)(?:\buncut\b|未删减版?)",
    },
    {
        "id": "ed-theatrical", "group": "ged", "name": "Theatrical Cut",
        "label": "THEATRICAL", "sub": "", "tag_left": "CUT", "icon": "star",
        "accent": "#E2C07D", "accent2": "#B45309", "tier": "accent",
        "pattern": r"(?i)(?:\btheatrical(?:[\s._-]?(?:cut|edition))?\b|院线版)",
    },
    {
        "id": "ed-special", "group": "ged", "name": "Special / Collector's Edition",
        "label": "SPECIAL ED", "sub": "", "tag_left": "SPEC", "icon": "star",
        "accent": "#FDE047", "accent2": "#EAB308", "tier": "accent",
        "pattern": r"(?i)(?:\b(?:special|collector'?s?|anniversary)[\s._-]?edition\b|收藏版|纪念版|特别版)",
    },
    {
        "id": "ed-bw", "group": "ged", "name": "B&W / Noir Edition",
        "label": "B&W NOIR", "sub": "MONO", "tag_left": "NOIR", "icon": "star",
        "accent": "#E2E8F0", "accent2": "#64748B", "tier": "silver",
        "pattern": r"(?i)(?:\b(?:b&w|black[\s._-]?and[\s._-]?white|noir[\s._-]?edition|chrome[\s._-]?edition)\b|黑白版)",
    },
    {
        "id": "ed-remastered", "group": "ged", "name": "Remastered",
        "label": "REMASTERED", "sub": "", "tag_left": "RESTORE", "icon": "star",
        "accent": "#E2C07D", "accent2": "#F5C451", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*\bcriterion\b)[\s\S]*(?:\b(?:remastered|restored|4k[\s._-]?restoration)\b|重制版|修复版)",
    },
    {
        "id": "ed-hybrid", "group": "ged", "name": "Hybrid",
        "label": "HYBRID", "sub": "", "tag_left": "MIX", "icon": "star",
        "accent": "#A78BFA", "accent2": "#38BDF8", "tier": "accent",
        "pattern": r"(?i)\bhybrid\b",
    },
    {
        "id": "ed-repack", "group": "ged", "name": "Repack",
        "label": "REPACK", "sub": "", "tag_left": "FIX", "icon": "star",
        "accent": "#94A3B8", "accent2": "#64748B", "tier": "silver",
        "pattern": r"(?i)\brepack\b",
    },
    {
        "id": "ed-proper", "group": "ged", "name": "Proper",
        "label": "PROPER", "sub": "", "tag_left": "FIX", "icon": "star",
        "accent": "#94A3B8", "accent2": "#64748B", "tier": "silver",
        "pattern": r"(?i)^(?![\s\S]*\brepack\b)[\s\S]*\bproper\b",
    },

    # =========================================================================
    # 13. STREAMING PLATFORMS (27 — International + Chinese!)
    # =========================================================================
    {
        "id": "sp-bcore", "group": "gsp", "name": "Sony Bravia Core",
        "label": "BRAVIA CORE", "sub": "SONY", "tag_left": "SONY", "icon": "sp_play",
        "accent": "#F5C451", "accent2": "#38BDF8", "tier": "gold",
        "pattern": r"(?i)\b(?:bcore|bravia[\s._-]?core|sony[\s._-]?core)\b",
    },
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
        "pattern": r"(?i)(?:\batvp\b|\bapple[\s._-]?tv(?:\+|\b))",
    },
    {
        "id": "sp-disney", "group": "gsp", "name": "Disney+",
        "label": "DISNEY+", "sub": "", "tag_left": "D+", "icon": "sp_disney",
        "accent": "#38BDF8", "accent2": "#1D4ED8", "tier": "accent",
        "pattern": r"(?i)(?:\bdsnp\b|\bdisney(?:\+|\b)|\bds\+)",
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
        "id": "sp-ma", "group": "gsp", "name": "Movies Anywhere",
        "label": "MA", "sub": "MOVIES", "tag_left": "MA", "icon": "sp_play",
        "accent": "#38BDF8", "accent2": "#0284C7", "tier": "accent",
        "pattern": r"(?i)\b(?:movies[\s._-]?anywhere|ma[\s._-]?web[\s._-]?dl)\b",
    },
    {
        "id": "sp-itunes", "group": "gsp", "name": "iTunes",
        "label": "iTUNES", "sub": "", "tag_left": "IT", "icon": "sp_apple",
        "accent": "#EC4899", "accent2": "#8B5CF6", "tier": "prism",
        "pattern": r"(?i)\b(?:itunes|it[\s._-]?web[\s._-]?dl)\b",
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
        "pattern": r"(?i)(?:\bpmtp\b|\bparamount(?:\+|\b))",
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
        "id": "sp-youtube", "group": "gsp", "name": "YouTube",
        "label": "YOUTUBE", "sub": "", "tag_left": "YT", "icon": "sp_play",
        "accent": "#FF0033", "accent2": "#DC2626", "tier": "accent",
        "pattern": r"(?i)\b(?:youtube|yt[\s._-]?web)\b",
    },
    {
        "id": "sp-mubi", "group": "gsp", "name": "MUBI",
        "label": "MUBI", "sub": "", "tag_left": "MUBI", "icon": "sp_play",
        "accent": "#60A5FA", "accent2": "#1D4ED8", "tier": "accent",
        "pattern": r"(?i)\bmubi\b",
    },
    {
        "id": "sp-bbc", "group": "gsp", "name": "BBC iPlayer",
        "label": "iPLAYER", "sub": "BBC", "tag_left": "BBC", "icon": "sp_play",
        "accent": "#F43F5E", "accent2": "#EC4899", "tier": "accent",
        "pattern": r"(?i)\b(?:iplayer|bbc[\s._-]?iplayer)\b",
    },
    {
        "id": "sp-nhk", "group": "gsp", "name": "NHK",
        "label": "NHK", "sub": "JP", "tag_left": "NHK", "icon": "tv",
        "accent": "#F8FAFC", "accent2": "#38BDF8", "tier": "silver",
        "pattern": r"(?i)\bnhk\b",
    },
    {
        "id": "sp-wowow", "group": "gsp", "name": "WOWOW",
        "label": "WOWOW", "sub": "JP", "tag_left": "TV", "icon": "tv",
        "accent": "#38BDF8", "accent2": "#0284C7", "tier": "accent",
        "pattern": r"(?i)\bwowow\b",
    },
    {
        "id": "sp-amc", "group": "gsp", "name": "AMC+",
        "label": "AMC+", "sub": "", "tag_left": "AMC", "icon": "sp_play",
        "accent": "#22D3EE", "accent2": "#0EA5E9", "tier": "accent",
        "pattern": r"(?i)(?:\bamcp\b|\bamc\+)",
    },
    {
        "id": "sp-showtime", "group": "gsp", "name": "Showtime",
        "label": "SHOWTIME", "sub": "", "tag_left": "SHO", "icon": "sp_play",
        "accent": "#EF4444", "accent2": "#B91C1C", "tier": "accent",
        "pattern": r"(?i)\b(?:showtime|sho[\s._-]?web)\b",
    },
    {
        "id": "sp-starz", "group": "gsp", "name": "STARZ",
        "label": "STARZ", "sub": "", "tag_left": "STRZ", "icon": "sp_play",
        "accent": "#E2E8F0", "accent2": "#38BDF8", "tier": "silver",
        "pattern": r"(?i)\b(?:starz|stz[\s._-]?web)\b",
    },
    # Chinese Domestic Streaming Platforms
    {
        "id": "sp-bilibili", "group": "gsp", "name": "Bilibili 哔哩哔哩",
        "label": "BILIBILI", "sub": "", "tag_left": "B站", "icon": "sp_bili",
        "accent": "#FB7299", "accent2": "#23ADE5", "tier": "accent",
        "pattern": r"(?i)(?:\bbilibili\b|\bb[\s._-]?global\b|哔哩哔哩|b站)",
    },
    {
        "id": "sp-iqiyi", "group": "gsp", "name": "爱奇艺 iQIYI",
        "label": "iQIYI", "sub": "爱奇艺", "tag_left": "爱奇艺", "icon": "sp_play",
        "accent": "#00CC4C", "accent2": "#10B981", "tier": "accent",
        "pattern": r"(?i)(?:\biqiyi\b|\biq[\s._-]?web\b|爱奇艺)",
    },
    {
        "id": "sp-wetv", "group": "gsp", "name": "腾讯视频 WeTV",
        "label": "腾讯视频", "sub": "WeTV", "tag_left": "腾讯", "icon": "sp_play",
        "accent": "#38BDF8", "accent2": "#FB923C", "tier": "prism",
        "pattern": r"(?i)(?:\bwetv\b|\btencent\b|腾讯视频)",
    },
    {
        "id": "sp-youku", "group": "gsp", "name": "优酷 YOUKU",
        "label": "优酷", "sub": "YOUKU", "tag_left": "优酷", "icon": "sp_play",
        "accent": "#38BDF8", "accent2": "#F43F5E", "tier": "prism",
        "pattern": r"(?i)(?:\byouku\b|优酷)",
    },
    {
        "id": "sp-mgtv", "group": "gsp", "name": "芒果TV MGTV",
        "label": "芒果TV", "sub": "MGTV", "tag_left": "芒果", "icon": "sp_play",
        "accent": "#FB923C", "accent2": "#F59E0B", "tier": "accent",
        "pattern": r"(?i)(?:\bmgtv\b|芒果tv|芒果)",
    },
    {
        "id": "sp-cctv", "group": "gsp", "name": "CCTV 4K",
        "label": "CCTV", "sub": "4K", "tag_left": "央视", "icon": "tv",
        "accent": "#EF4444", "accent2": "#F5C451", "tier": "gold",
        "pattern": r"(?i)(?:\bcctv[\s._-]?(?:4k|8k|6|1)?\b|央视)",
    },
    {
        "id": "sp-viutv", "group": "gsp", "name": "ViuTV / Viu",
        "label": "ViuTV", "sub": "HK", "tag_left": "VIU", "icon": "tv",
        "accent": "#00AEEF", "accent2": "#FBBF24", "tier": "accent",
        "pattern": r"(?i)\b(?:viutv|viu)\b",
    },

    # =========================================================================
    # 14. AUDIO LANGUAGE (20 — Chinese Voice Dubbing + World Languages!)
    # =========================================================================
    {
        "id": "lang-mc", "group": "gla", "name": "国粤双语",
        "label": "国粤双语", "sub": "", "tag_left": "音轨", "icon": "lang",
        "accent": "#F5C451", "accent2": "#FB7185", "tier": "gold",
        "pattern": r"(?i)(?:国粤|粤国|国粤双语|国配[\s\S]*粤配|mandarin[\s\S]*cantonese|cantonese[\s\S]*mandarin)",
    },
    {
        "id": "lang-shangyi", "group": "gla", "name": "上译经典配音",
        "label": "上译配音", "sub": "经典", "tag_left": "上译", "icon": "lang",
        "accent": "#F5C451", "accent2": "#E11D48", "tier": "gold",
        "pattern": r"(?i)(?:上译|上海电影译制厂|上译国配)",
    },
    {
        "id": "lang-tw", "group": "gla", "name": "台配国语",
        "label": "台配国语", "sub": "TW", "tag_left": "台配", "icon": "lang",
        "accent": "#38BDF8", "accent2": "#FB7185", "tier": "accent",
        "pattern": r"(?i)(?:台配|台湾国语|台配国语)",
    },
    {
        "id": "lang-theatrical-zh", "group": "gla", "name": "公映国语",
        "label": "公映国语", "sub": "CN", "tag_left": "公映", "icon": "lang",
        "accent": "#F43F5E", "accent2": "#F5C451", "tier": "accent",
        "pattern": r"(?i)(?:公映国语|公映国配|院线国语)",
    },
    {
        "id": "lang-zh", "group": "gla", "name": "国语配音",
        "label": "国语", "sub": "CN", "tag_left": "音轨", "icon": "lang",
        "accent": "#FB7185", "accent2": "#F43F5E", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*(?:国粤|粤国|粤语|粤配|上译|台配|公映国语|公映国配|院线国语|\bcantonese\b))[\s\S]*(?:国语|国配|普通话|\bmandarin\b|\bcmn\b)",
    },
    {
        "id": "lang-yue", "group": "gla", "name": "粤语配音",
        "label": "粤语", "sub": "HK", "tag_left": "音轨", "icon": "lang",
        "accent": "#FBBF24", "accent2": "#F59E0B", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*(?:国粤|粤国|国语|国配|\bmandarin\b))[\s\S]*(?:粤语|粤配|\bcantonese\b|\byue\b)",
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
    {
        "id": "lang-fr", "group": "gla", "name": "French Audio",
        "label": "FRA", "sub": "", "tag_left": "LANG", "icon": "lang",
        "accent": "#60A5FA", "accent2": "#F43F5E", "tier": "accent",
        "pattern": r"(?i)(?:\bfrench\b|\bfra\b|\bfre\b|\bvff\b|\btruefrench\b|法语)",
    },
    {
        "id": "lang-de", "group": "gla", "name": "German Audio",
        "label": "DEU", "sub": "", "tag_left": "LANG", "icon": "lang",
        "accent": "#FBBF24", "accent2": "#EF4444", "tier": "accent",
        "pattern": r"(?i)(?:\bgerman\b|\bdeu\b|\bger\b|德语)",
    },
    {
        "id": "lang-es", "group": "gla", "name": "Spanish Audio",
        "label": "ESP", "sub": "", "tag_left": "LANG", "icon": "lang",
        "accent": "#F59E0B", "accent2": "#EF4444", "tier": "accent",
        "pattern": r"(?i)(?:\bspanish\b|\besp\b|\bspa\b|\blatino\b|西语|西班牙语)",
    },
    {
        "id": "lang-it", "group": "gla", "name": "Italian Audio",
        "label": "ITA", "sub": "", "tag_left": "LANG", "icon": "lang",
        "accent": "#34D399", "accent2": "#F43F5E", "tier": "accent",
        "pattern": r"(?i)(?:\bitalian\b|\bita\b|意语|意大利语)",
    },
    {
        "id": "lang-ru", "group": "gla", "name": "Russian Audio",
        "label": "RUS", "sub": "", "tag_left": "LANG", "icon": "lang",
        "accent": "#60A5FA", "accent2": "#EF4444", "tier": "accent",
        "pattern": r"(?i)(?:\brussian\b|\brus\b|俄语)",
    },
    {
        "id": "lang-pt", "group": "gla", "name": "Portuguese Audio",
        "label": "POR", "sub": "", "tag_left": "LANG", "icon": "lang",
        "accent": "#22C55E", "accent2": "#FACC15", "tier": "accent",
        "pattern": r"(?i)(?:\bportuguese\b|\bpor\b|\bpt[\s._-]?br\b|葡语)",
    },
    {
        "id": "lang-th", "group": "gla", "name": "Thai Audio",
        "label": "THA", "sub": "", "tag_left": "LANG", "icon": "lang",
        "accent": "#38BDF8", "accent2": "#F43F5E", "tier": "accent",
        "pattern": r"(?i)(?:\bthai\b|\btha\b|泰语)",
    },
    {
        "id": "lang-hi", "group": "gla", "name": "Hindi Audio",
        "label": "HIN", "sub": "", "tag_left": "LANG", "icon": "lang",
        "accent": "#FB923C", "accent2": "#22C55E", "tier": "accent",
        "pattern": r"(?i)(?:\bhindi\b|\bhin\b|印地语)",
    },
    {
        "id": "lang-ar", "group": "gla", "name": "Arabic Audio",
        "label": "ARA", "sub": "", "tag_left": "LANG", "icon": "lang",
        "accent": "#10B981", "accent2": "#F5C451", "tier": "accent",
        "pattern": r"(?i)(?:\barabic\b|\bara\b|阿语|阿拉伯语)",
    },
    {
        "id": "lang-vi", "group": "gla", "name": "Vietnamese Audio",
        "label": "VIE", "sub": "", "tag_left": "LANG", "icon": "lang",
        "accent": "#EF4444", "accent2": "#FACC15", "tier": "accent",
        "pattern": r"(?i)(?:\bvietnamese\b|\bvie\b|越语|越南语)",
    },

    # =========================================================================
    # 15. SUBTITLES (8 — Special FX & Language/Source Tiers, decoupled from ASS!)
    # =========================================================================
    {
        "id": "sub-fx", "group": "gsub", "name": "特效字幕",
        "label": "特效字幕", "sub": "FX", "tag_left": "FX", "icon": "sub",
        "accent": "#F5C451", "accent2": "#F472B6", "tier": "gold",
        "pattern": r"(?i)(?:特效字幕|特效双语|双语特效|特效简繁|简繁特效|特效中字|内封特效|diy特效)",
    },
    {
        "id": "sub-chs-eng", "group": "gsub", "name": "简英双语字幕",
        "label": "简英双语", "sub": "SUB", "tag_left": "SUB", "icon": "sub",
        "accent": "#34D399", "accent2": "#38BDF8", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*(?:特效字幕|特效双语|双语特效|特效简繁|简繁特效|特效中字|内封特效|diy特效))[\s\S]*(?:简英|简英双语|简英字幕|chs[\s._&-]?eng)",
    },
    {
        "id": "sub-cht-eng", "group": "gsub", "name": "繁英双语字幕",
        "label": "繁英双语", "sub": "SUB", "tag_left": "SUB", "icon": "sub",
        "accent": "#2DD4BF", "accent2": "#818CF8", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*(?:特效字幕|特效双语|双语特效|特效简繁|简繁特效|特效中字|内封特效|diy特效|简英))[\s\S]*(?:繁英|繁英双语|繁英字幕|cht[\s._&-]?eng)",
    },
    {
        "id": "sub-bilingual", "group": "gsub", "name": "双语字幕",
        "label": "双语字幕", "sub": "", "tag_left": "SUB", "icon": "sub",
        "accent": "#34D399", "accent2": "#38BDF8", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*(?:特效字幕|特效双语|双语特效|特效简繁|简繁特效|特效中字|内封特效|diy特效|简英|繁英))[\s\S]*(?:双语字幕|中英双字|中英字幕|英中|中日双字|中韩双字)",
    },
    {
        "id": "sub-official", "group": "gsub", "name": "官译中字",
        "label": "官译中字", "sub": "OFFICIAL", "tag_left": "SUB", "icon": "sub",
        "accent": "#60A5FA", "accent2": "#F5C451", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*(?:特效字幕|特效双语|双语特效|特效简繁|简繁特效|特效中字|内封特效|diy特效|双语字幕|简英|繁英))[\s\S]*(?:官译|官方中字|官中|官方字幕|台版中字|港版中字)",
    },
    {
        "id": "sub-chs-cht", "group": "gsub", "name": "简繁内封字幕",
        "label": "简繁内封", "sub": "SUB", "tag_left": "SUB", "icon": "sub",
        "accent": "#FDA4AF", "accent2": "#C084FC", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*(?:特效字幕|特效双语|双语特效|特效简繁|简繁特效|特效中字|内封特效|diy特效|双语字幕|简英|繁英|官译|官方中字|官中|官方字幕))[\s\S]*(?:简繁内封|简繁中字|简繁字幕|简繁|chs[\s._&-]?cht)",
    },
    {
        "id": "sub-zh", "group": "gsub", "name": "中文字幕",
        "label": "中文字幕", "sub": "ZH", "tag_left": "SUB", "icon": "sub",
        "accent": "#FDA4AF", "accent2": "#FB7185", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*(?:特效字幕|特效双语|双语特效|特效简繁|简繁特效|特效中字|内封特效|diy特效|双语字幕|中英双字|中英字幕|简英|繁英|英中|官译|官方中字|官中|官方字幕|简繁))[\s\S]*(?:中字|中文字幕|简体|繁体|内封中字|内嵌中字|\bchs\b|\bcht\b|\bchi\b|\bchinese[\s._-]?sub\b)",
    },
    {
        "id": "sub-raw", "group": "gsub", "name": "无字 Raw",
        "label": "RAW 无字", "sub": "NO SUB", "tag_left": "RAW", "icon": "sub",
        "accent": "#94A3B8", "accent2": "#64748B", "tier": "silver",
        "pattern": r"(?i)(?:\braws?\b(?![\s\S]*(?:pcm|lpcm))|无字幕|生肉)",
    },

    # =========================================================================
    # 16. SUBTITLE FORMAT (4 — ASS/SSA, PGS/SUP, SRT, VOBSUB — independent of FX!)
    # =========================================================================
    {
        "id": "sfmt-ass", "group": "gsfmt", "name": "ASS / SSA",
        "label": "ASS", "sub": "SSA", "tag_left": "SUB", "icon": "sub",
        "accent": "#67E8F9", "accent2": "#A78BFA", "tier": "accent",
        "pattern": r"(?i)(?:\.(?:ass|ssa)\b|\bssa\b|\b(?:kick|bad|smart|dumb|hard|jack)[\s._-]+ass\b[\s\S]*(?:[\s._\-\[(])ass(?=$|[\s._\-\])]|字幕)|^(?![\s\S]*\b(?:kick|bad|smart|dumb|hard|jack)[\s._-]+ass\b)[\s\S]*(?:^|[\s._\-\[(])ass(?=$|[\s._\-\])]|字幕))",
    },
    {
        "id": "sfmt-pgs", "group": "gsfmt", "name": "PGS / SUP",
        "label": "PGS", "sub": "SUP", "tag_left": "SUB", "icon": "sub",
        "accent": "#60A5FA", "accent2": "#F5C451", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*(?:\.(?:ass|ssa)\b|\bssa\b|\b(?:kick|bad|smart|dumb|hard|jack)[\s._-]+ass\b[\s\S]*(?:[\s._\-\[(])ass(?=$|[\s._\-\])]|字幕)))(?!(?=(?![\s\S]*\b(?:kick|bad|smart|dumb|hard|jack)[\s._-]+ass\b)[\s\S]*(?:^|[\s._\-\[(])ass(?=$|[\s._\-\])]|字幕)))[\s\S]*(?:\.sup\b|\b(?:pgs|hdmv_pgs(?:_subtitle)?)\b|(?:^|[._\-\[(])sup(?=$|[._\-\])]|字幕))",
    },
    {
        "id": "sfmt-srt", "group": "gsfmt", "name": "SRT / SubRip",
        "label": "SRT", "sub": "SUBRIP", "tag_left": "SUB", "icon": "sub",
        "accent": "#34D399", "accent2": "#38BDF8", "tier": "accent",
        "pattern": r"(?i)^(?![\s\S]*(?:\.(?:ass|ssa)\b|\bssa\b|\b(?:kick|bad|smart|dumb|hard|jack)[\s._-]+ass\b[\s\S]*(?:[\s._\-\[(])ass(?=$|[\s._\-\])]|字幕)))(?!(?=(?![\s\S]*\b(?:kick|bad|smart|dumb|hard|jack)[\s._-]+ass\b)[\s\S]*(?:^|[\s._\-\[(])ass(?=$|[\s._\-\])]|字幕)))(?![\s\S]*(?:\.sup\b|\b(?:pgs|hdmv_pgs(?:_subtitle)?)\b|(?:^|[._\-\[(])sup(?=$|[._\-\])]|字幕)))[\s\S]*(?:\.srt\b|\bsubrip\b|(?:^|[\s._\-\[(])srt(?=$|[\s._\-\])]|字幕))",
    },
    {
        "id": "sfmt-vob", "group": "gsfmt", "name": "VobSub / DVD",
        "label": "VOBSUB", "sub": "DVD", "tag_left": "SUB", "icon": "sub",
        "accent": "#94A3B8", "accent2": "#FBBF24", "tier": "silver",
        "pattern": r"(?i)^(?![\s\S]*(?:\.(?:ass|ssa)\b|\bssa\b|\b(?:kick|bad|smart|dumb|hard|jack)[\s._-]+ass\b[\s\S]*(?:[\s._\-\[(])ass(?=$|[\s._\-\])]|字幕)))(?!(?=(?![\s\S]*\b(?:kick|bad|smart|dumb|hard|jack)[\s._-]+ass\b)[\s\S]*(?:^|[\s._\-\[(])ass(?=$|[\s._\-\])]|字幕)))(?![\s\S]*(?:\.sup\b|\b(?:pgs|hdmv_pgs(?:_subtitle)?)\b|(?:^|[._\-\[(])sup(?=$|[._\-\])]|字幕)|\.srt\b|\bsubrip\b|(?:^|[\s._\-\[(])srt(?=$|[\s._\-\])]|字幕)))[\s\S]*(?:\b(?:vobsub|dvd_subtitle|dvdsub)\b|\bidx[\s._+-]*sub\b)",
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
    print("Grand Slam Catalog integrity OK!")
