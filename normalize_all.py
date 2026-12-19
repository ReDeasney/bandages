"""
Tightly crops and normalizes all PNGs in cinema-glass, floating-logo, and studio-pro
to fill ~94% of 128px height (matching Signature Art's generous, crystal-clear in-app scale!).
"""
import json
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent
TARGET_H = 128


def normalize_png(png_path: Path, pad_y: int = 3, pad_x: int = 4) -> int:
    im = Image.open(png_path).convert("RGBA")
    alpha = im.split()[3]
    # Threshold > 35 ignores outer drop-shadow/glow halo so the actual badge frame fills 95% height!
    mask = alpha.point(lambda a: 255 if a > 35 else 0)
    bbox = mask.getbbox()
    if not bbox:
        return im.width
    x0 = max(0, bbox[0] - 2)
    y0 = max(0, bbox[1] - 2)
    x1 = min(im.width, bbox[2] + 2)
    y1 = min(im.height, bbox[3] + 2)
    cropped = im.crop((x0, y0, x1, y1))

    inner_h = TARGET_H - pad_y * 2
    scale = inner_h / cropped.height
    new_w = max(1, int(round(cropped.width * scale)))
    new_h = inner_h
    resized = cropped.resize((new_w, new_h), Image.LANCZOS)

    canvas = Image.new("RGBA", (new_w + pad_x * 2, TARGET_H), (0, 0, 0, 0))
    canvas.paste(resized, (pad_x, (TARGET_H - new_h) // 2), resized)
    canvas.save(png_path, optimize=True)
    return canvas.width


def main(prefix: str = None):
    dim_path = ROOT / "assets" / "dimensions.json"
    dims = json.loads(dim_path.read_text(encoding="utf-8")) if dim_path.exists() else {}
    for style in ("cinema-glass", "floating-logo", "studio-pro"):
        d = ROOT / "assets" / "png" / style
        wmap = dims.get(style, {}) if prefix else {}
        files = sorted(d.glob(f"{prefix}*.png" if prefix else "*.png"))
        for p in files:
            wmap[p.stem] = normalize_png(p)
        dims[style] = wmap
        print(f"Normalized {style}: {len(files)} PNGs -> full-bleed 128px height")
    dim_path.write_text(json.dumps(dims, indent=2), encoding="utf-8")


if __name__ == "__main__":
    import sys
    pref = sys.argv[2] if len(sys.argv) >= 3 and sys.argv[1] == "--prefix" else None
    main(pref)
