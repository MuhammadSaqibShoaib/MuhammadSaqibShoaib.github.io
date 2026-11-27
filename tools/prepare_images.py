"""Convert the 1600x1200 portfolio PNGs into web-sized WebP files.

Usage:
    python tools/prepare_images.py "D:/Bidding data/upwork/portfolio-media"

Writes assets/img/<slug>/<name>.webp (1280 px wide) and
assets/img/<slug>/<name>-sm.webp (640 px wide) for every PNG in each
project folder. Folders are matched by the slug after the number prefix,
e.g. "01-golden-mend" -> "golden-mend".
"""
import re
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "img"
SIZES = {"": 1280, "-sm": 640}


def main(src_dir: str) -> None:
    src = Path(src_dir)
    total = 0
    for folder in sorted(p for p in src.iterdir() if p.is_dir()):
        slug = re.sub(r"^\d+-", "", folder.name)
        pngs = sorted(folder.glob("*.png"))
        if not pngs:
            continue
        dest = OUT / slug
        dest.mkdir(parents=True, exist_ok=True)
        for png in pngs:
            name = re.sub(r"^\d+-", "", png.stem)
            with Image.open(png) as im:
                im = im.convert("RGB")
                for suffix, width in SIZES.items():
                    h = round(im.height * width / im.width)
                    out = dest / f"{name}{suffix}.webp"
                    im.resize((width, h), Image.LANCZOS).save(out, "WEBP", quality=80, method=6)
                    total += out.stat().st_size
        print(f"{slug}: {len(pngs)} images")
    print(f"total {total / 1024 / 1024:.1f} MB")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else str(ROOT.parent.parent / "portfolio-media"))
