import sys
import os
from pathlib import Path
from PIL import Image

VALID_COUNTS = {4: 2, 9: 3, 16: 4}


def split_image(image_path: str, n: int) -> None:
    if n not in VALID_COUNTS:
        print(f"Error: N must be one of {list(VALID_COUNTS.keys())}, got {n}")
        sys.exit(1)

    src = Path(image_path).resolve()
    if not src.exists():
        print(f"Error: file not found: {src}")
        sys.exit(1)

    grid = VALID_COUNTS[n]
    img = Image.open(src)
    w, h = img.size
    tile_w = w // grid
    tile_h = h // grid

    out_dir = src.parent / f"{src.stem}_{n}"
    out_dir.mkdir(exist_ok=True)

    ext = src.suffix.lower()

    for row in range(grid):
        for col in range(grid):
            left = col * tile_w
            top = row * tile_h
            right = left + tile_w
            bottom = top + tile_h
            tile = img.crop((left, top, right, bottom))
            tile.save(out_dir / f"{col}_{row}{ext}")

    print(f"Saved {n} tiles to {out_dir}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python split_image.py <image_path> <4|9|16>")
        sys.exit(1)

    split_image(sys.argv[1], int(sys.argv[2]))
