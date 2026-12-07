"""Inspect one sticker set and render its decoded first frames. Requires Pillow."""
import argparse
import csv
import hashlib
from pathlib import Path

from PIL import Image, ImageDraw


def inspect(path):
    with Image.open(path) as im:
        first = im.convert("RGBA")
        loop = im.info.get("loop", "")
        delays = []
        for index in range(im.n_frames):
            im.seek(index)
            im.load()
            delays.append(im.info.get("duration", 0))
        row = [path.name, im.format, *im.size, path.stat().st_size, im.n_frames,
               loop, sum(delays), "|".join(map(str, delays)),
               hashlib.sha256(path.read_bytes()).hexdigest()]
    return row, first


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("images", type=Path)
    parser.add_argument("new_output", type=Path)
    args = parser.parse_args()
    paths = sorted(p for p in args.images.iterdir()
                   if p.is_file() and p.suffix.lower() in {".png", ".apng", ".gif"})
    if not paths:
        parser.error("No PNG, APNG or GIF files in input directory")
    rows = []
    sheet = Image.new("RGB", (4 * 220, ((len(paths) + 3) // 4) * 135), "white")
    draw = ImageDraw.Draw(sheet)
    for i, path in enumerate(paths):
        row, first = inspect(path)
        rows.append([i + 1, *row])
        first.thumbnail((104, 104), Image.Resampling.LANCZOS)
        x, y = (i % 4) * 220, (i // 4) * 135
        for side, color in enumerate(("white", "#262626")):
            tile = Image.new("RGBA", (108, 108), color)
            tile.alpha_composite(first, ((108-first.width)//2, (108-first.height)//2))
            sheet.paste(tile.convert("RGB"), (x + 108 * side, y))
        draw.text((x + 4, y + 110), f"{i+1:02d}", fill="black")
    args.new_output.mkdir(parents=True, exist_ok=False)
    with (args.new_output / "files.csv").open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["tile", "file", "format", "width", "height", "bytes",
                         "frames", "loop_raw", "total_ms", "frame_ms", "sha256"])
        writer.writerows(rows)
    sheet.save(args.new_output / "first-frames.png")


if __name__ == "__main__":
    main()
