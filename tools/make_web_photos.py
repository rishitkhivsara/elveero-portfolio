"""Make web-sized copies of approved photos for the Elveero portfolio.

Usage:
  python tools/make_web_photos.py <project-id> <source-folder> <name>=<filename> [<name>=<filename> ...]

Example:
  python tools/make_web_photos.py parshwa "C:/Users/DELL/Desktop/Project Photos/Parshwa Impex" \
      cabin-1="IMG_0012.JPG" cabin-2="IMG_0015.JPG" recep-1="IMG_0031.JPG"

Writes img/<project-id>-<name>.jpg (max 1600px, for the full-screen viewer)
and img/<project-id>-<name>-s.jpg (max 640px, for grid tiles and cards).
Originals are only read, never changed.
"""
import os
import sys

from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "img")


def main():
    if len(sys.argv) < 4:
        print(__doc__)
        sys.exit(1)
    pid, src = sys.argv[1], sys.argv[2]
    os.makedirs(OUT, exist_ok=True)
    for pair in sys.argv[3:]:
        name, fname = pair.split("=", 1)
        im = ImageOps.exif_transpose(Image.open(os.path.join(src, fname))).convert("RGB")
        big = im.copy()
        big.thumbnail((1600, 1600), Image.LANCZOS)
        big.save(os.path.join(OUT, f"{pid}-{name}.jpg"), quality=80, optimize=True, progressive=True)
        small = im.copy()
        small.thumbnail((640, 640), Image.LANCZOS)
        small.save(os.path.join(OUT, f"{pid}-{name}-s.jpg"), quality=76, optimize=True, progressive=True)
        print(f"{pid}-{name}: {fname} -> {big.size[0]}x{big.size[1]}")


if __name__ == "__main__":
    main()
