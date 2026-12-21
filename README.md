<div align="center">

# CineBadges · 旗舰影院徽章包

**215 枚大满贯影视规格徽章 · 17 个互不冲突分组 · 5 套高定视觉主题**  
专为 **WWPlayer / Nuvio / Fusion** 流媒体与影音播放器打造，全面适配音视频流元数据、国际场景（Scene / P2P）、蓝光发烧原盘与中文 PT / NAS 命名规则

![Badges](https://img.shields.io/badge/Badges-215%20Grand%20Slam-F5C451?style=flat-square)
![Groups](https://img.shields.io/badge/Groups-17-38BDF8?style=flat-square)
![Themes](https://img.shields.io/badge/Themes-5%20Styles-C084FC?style=flat-square)
![Format](https://img.shields.io/badge/Format-128px%204x%20PNG%20%2B%20SVG-34D399?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-94A3B8?style=flat-square)

</div>

---

## 五套视觉方案横向对比

![CineBadges 五大视觉方案横向对比](./previews/showcase-comparison.png)

---

## 一键导入 Nuvio（直接复制链接）

在 Nuvio 中打开 **设置 → 徽章包 / Badge URL**，粘贴下方任意一条 JSON 地址即可导入（支持同时导入多套方案随时切换）。

### 标准版（GitHub Raw · 128px 4× 满画幅透明 PNG，全端兼容）

| 风格 | 简介 | 导入链接（复制整行） |
| :--- | :--- | :--- |
| **Signature**（主推） | 独立精雕影院艺术品牌标，95% 满画幅占高 | `https://raw.githubusercontent.com/ReDeasney/bandages/refs/heads/main/Signature.json` |
| **Glass** | 真·全半圆液态玻璃胶囊（去生硬外框，Apple VisionOS 风格） | `https://raw.githubusercontent.com/ReDeasney/bandages/refs/heads/main/Glass.json` |
| **Floating** | 纯悬浮品牌字标 + 金属/棱镜渐变 | `https://raw.githubusercontent.com/ReDeasney/bandages/refs/heads/main/Floating.json` |
| **Simple** | 无框极简双色：左侧语义色块 + 右侧悬浮锐利字标 | `https://raw.githubusercontent.com/ReDeasney/bandages/refs/heads/main/Simple.json` |
| **Pixel** | 无框纯 16-bit 悬浮像素精灵与街机点阵字标 | `https://raw.githubusercontent.com/ReDeasney/bandages/refs/heads/main/Pixel.json` |

### 国内加速版（jsDelivr CDN · 图片加载更快）

| 风格 | CDN 加速导入链接 |
| :--- | :--- |
| **Signature (CDN · 主推)** | `https://cdn.jsdelivr.net/gh/ReDeasney/bandages@main/cdn/Signature.json` |
| **Glass (CDN)** | `https://cdn.jsdelivr.net/gh/ReDeasney/bandages@main/cdn/Glass.json` |
| **Floating (CDN)** | `https://cdn.jsdelivr.net/gh/ReDeasney/bandages@main/cdn/Floating.json` |
| **Simple (CDN)** | `https://cdn.jsdelivr.net/gh/ReDeasney/bandages@main/cdn/Simple.json` |
| **Pixel (CDN)** | `https://cdn.jsdelivr.net/gh/ReDeasney/bandages@main/cdn/Pixel.json` |

<details>
<summary>矢量 SVG 版 JSON 预设（可选，适合支持 SVG 渲染的客户端）</summary>

- **Cinema Glass (SVG · CDN)**：`https://cdn.jsdelivr.net/gh/ReDeasney/bandages@main/presets/cdn-svg/badges-cinema-glass.json`
- **Floating Wordmark (SVG · CDN)**：`https://cdn.jsdelivr.net/gh/ReDeasney/bandages@main/presets/cdn-svg/badges-floating-logo.json`
- **Studio Pro (SVG · CDN)**：`https://cdn.jsdelivr.net/gh/ReDeasney/bandages@main/presets/cdn-svg/badges-studio-pro.json`
- **Pixel Retro (SVG · CDN)**：`https://cdn.jsdelivr.net/gh/ReDeasney/bandages@main/presets/cdn-svg/badges-pixel-retro.json`

</details>

---

## 全套 215 枚大满贯徽章完整预览

<details open>
<summary><strong>Signature · 影院艺术标（215 枚全览）</strong></summary>

![Signature 215 Badges](./previews/showcase-signature-art.png)

</details>

<details>
<summary><strong>Glass · 微光胶囊（215 枚全览）</strong></summary>

![Glass 215 Badges](./previews/showcase-cinema-glass.png)

</details>

<details>
<summary><strong>Floating · 悬浮字标（215 枚全览）</strong></summary>

![Floating 215 Badges](./previews/showcase-floating-logo.png)

</details>

<details>
<summary><strong>Simple · 极简双色（215 枚全览）</strong></summary>

![Simple 215 Badges](./previews/showcase-studio-pro.png)

</details>

<details>
<summary><strong>Pixel · 复古像素（215 枚全览）</strong></summary>

![Pixel 215 Badges](./previews/showcase-pixel-retro.png)

</details>

---

## 17 个独立分组明细（共 215 枚大满贯，全套强互斥零重复）

每个分组相互独立，支持同时点亮多个维度，同时每条正则内置单向层级强互斥规则（在分组与非分组播放器中均不会重复亮标，支持宽银幕裁切分辨率如 `3840x1600`/`3840x1920` 与音视频流元数据匹配）：

| # | 分组名 | Group ID | 数量 | 涵盖格式（按匹配优先级排序） |
| :-: | :--- | :---: | :-: | :--- |
| 1 | **分辨率** | `gr` | 8 | 8K UHD, 4K UHD, 2K QHD, 1080p FHD, 720p HD, 576p PAL, 480p SD, 360p LD |
| 2 | **片源封装** | `gs` | 21 | UHD REMUX, REMUX, DVD REMUX, UHD BDMV 原盘, BDMV 原盘, UHD Blu-ray, Blu-ray, WEB-DL, WEBRip, WEB, UHDTV, HDTV, HDRip, DVD, LaserDisc, VHS, HC 硬字幕, SCR, TC, TS, CAM |
| 3 | **蓝光碟规格** | `gdisc` | 4 | BD100, BD66, BD50, BD25 |
| 4 | **动态范围与 3D** | `gv` | 14 | DV·HDR10+, DV·HDR10, Dolby Vision, HDR10+ Adaptive, HDR10+, HDR Vivid 菁彩, HDR10, HLG, HDR, AI 4K Upscale, 3D HSBS, 3D HOU, 3D MVC, SDR |
| 5 | **杜比视界规格** | `gdv` | 8 | DV P7 FEL, DV P7 MEL, DV P7, DV P8.1, DV P8.4, DV P8, DV P5, DV P4 |
| 6 | **视频编码** | `gvc` | 12 | VVC (H.266), AV1, HEVC (H.265), AVC (H.264), VP9, VP8, Apple ProRes, VC-1, MPEG-4, MPEG-2, XviD, WMV |
| 7 | **封装格式** | `gctn` | 10 | MKV, MP4, M2TS, ISO, MOV, TS, WEBM, AVI, FLV, STRM |
| 8 | **色深** | `gbd` | 3 | 12-Bit, 10-Bit, 8-Bit |
| 9 | **色域与采样** | `gcs` | 5 | BT.2020, DCI-P3, BT.709, 4:4:4, 4:2:2 |
| 10 | **音频格式** | `ga` | 30 | Atmos·TrueHD, Atmos·DD+, Dolby Atmos, Auro-3D, DTS:X·MA, DTS:X, TrueHD, DTS-HD MA, DTS-HD HRA, DTS-HD, DTS 96/24, DTS Neo:X, DTS-ES, DTS, Dolby AC-4, DD+ (EAC3), DD-EX, DD (AC-3), Audio Vivid 菁彩声, DSD/SACD, LPCM, FLAC, ALAC, APE, WAV, OPUS, HE-AAC, AAC, OGG Vorbis, MP3 |
| 11 | **声道布局** | `gc` | 14 | 9.1.6, 9.1.4, 7.1.4, 7.1.2, 7.1, 6.1, 5.1.4, 5.1.2, 5.1, 4.0, 3.1, 2.1, 2.0, 1.0 |
| 12 | **帧率** | `gfps` | 9 | 144, 120, 90, 60/HFR, 50, 48, 30, 25, 24 FPS |
| 13 | **特供版本** | `ged` | 18 | IMAX Enhanced, IMAX, Open Matte, Criterion, 35mm/70mm Film, SeaDex, Director's Cut, Final Cut, Extended, Unrated, Uncut, Theatrical, Special/Collector's, B&W Noir, Remastered, Hybrid, Repack, Proper |
| 14 | **流媒体平台** | `gsp` | 27 | Sony Bravia Core, Netflix, Apple TV+, Disney+, Max/HBO, Prime Video, Movies Anywhere, iTunes, Hulu, Paramount+, Peacock, Crunchyroll, YouTube, MUBI, BBC iPlayer, NHK, WOWOW, AMC+, Showtime, STARZ, Bilibili, 爱奇艺, 腾讯视频, 优酷, 芒果TV, CCTV 4K, ViuTV |
| 15 | **音轨语言** | `gla` | 20 | 国粤双语, 上译配音, 台配国语, 公映国语, 国语, 粤语, Multi 多音轨, ENG, JPN, KOR, FRA, DEU, ESP, ITA, RUS, POR, THA, HIN, ARA, VIE |
| 16 | **字幕规格** | `gsub` | 8 | 特效字幕 FX, 简英双语, 繁英双语, 双语字幕, 官译中字, 简繁内封, 中文字幕, RAW 无字 |
| 17 | **字幕格式** | `gsfmt` | 4 | ASS/SSA, PGS/SUP, SRT/SubRip, VobSub/DVD |

---

## Nuvio 导入步骤

1. 打开 Nuvio（或兼容 Fusion 徽章协议的播放器）：
   - **移动端**：`设置 → 播放源 / Streams → 徽章包 / Badge URL`
   - **电视端**：`设置 → 布局 / Layout → 播放源 / Streams → Badge URL`
2. 粘贴上方任意一条 `.json` 链接，点击 **添加 / Import** 并点击 **应用**。
3. > **小提示**：部分 Nuvio 版本导入 URL 后直接退出设置页即可生效，若遇到点击保存反而清空的情况，直接导入后返回即可。

---

## 仓库目录结构与二次定制

```text
bandages/
├── badges-cinema-glass.json      # 方案一（默认 GitHub Raw PNG）
├── badges-floating-logo.json     # 方案二（默认 GitHub Raw PNG）
├── badges-studio-pro.json        # 方案三（默认 GitHub Raw PNG）
├── badges-pixel-retro.json       # 方案四（默认 GitHub Raw PNG · 复古像素风）
├── presets/
│   ├── raw/                      # GitHub Raw PNG 预设
│   ├── cdn/                      # jsDelivr 加速 PNG 预设
│   ├── svg/                      # GitHub Raw SVG 预设
│   └── cdn-svg/                  # jsDelivr 加速 SVG 预设
├── assets/
│   ├── png/{cinema-glass,floating-logo,studio-pro,pixel-retro}/  # 432 枚 128px 高清透明 PNG
│   └── svg/{cinema-glass,floating-logo,studio-pro,pixel-retro}/  # 432 枚矢量 SVG
├── previews/                     # 对比预览图与各方案 108 枚全景图
├── preview.html                  # 本地交互式正则测试与主题切换器
├── catalog.py                    # 108 枚徽章定义、分组与正则库
├── renderer.py                   # Playwright 现代三主题渲染引擎
├── pixel_renderer.py             # 16-bit 复古像素风渲染引擎（Pillow 点阵）
├── build_json.py                 # 预设生成与正则回归测试脚本
└── build_showcase.py             # 全景预览图与交互页生成器
```

### 自定义配色、增删徽章或 Fork 托管

```bash
# 1. 修改 catalog.py 或 renderer.py 后重新渲染三套 PNG + SVG
python renderer.py

# 2. 替换成你自己的 GitHub 仓库并运行正则回归测试
python build_json.py --repo <你的用户名>/<仓库名>

# 3. 重新生成预览图与本地交互测试页 preview.html
python build_showcase.py
```

## License

[MIT License](./LICENSE)
