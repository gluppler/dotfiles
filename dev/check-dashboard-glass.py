from itertools import groupby
from pathlib import Path
import sys

from PIL import Image, ImageChops


def read_panel(path):
    with Image.open(path) as image:
        if image.width > image.height:
            width = round(image.width * 530 / 2560)
            image = image.crop((image.width - width, 0, image.width, image.height))
        return image.convert("RGB")


def check(directory):
    base = read_panel(directory / "clear.png")
    width, height = base.size
    if abs(width / height - 530 / 1440) > 0.002:
        raise ValueError(f"{directory}: expected a 16:9 desktop or its rightmost 530/2560")
    top = round(height / 15)
    masks = (1, 2, 4, 8, 16, 32, 64, 65, 96, 126)
    for name in ("full", "restored", *(f"section-{mask}" for mask in masks)):
        shot = read_panel(directory / f"{name}.png")
        if shot.size != base.size:
            raise ValueError(f"{name}: resolution changed")
        diff = ImageChops.difference(base, shot).crop((0, top, width, height))
        bounds = diff.getbbox()
        if not bounds:
            raise ValueError(f"{name}: missing dashboard")
        left, start, right, end = bounds
        full = name in ("full", "restored")
        margin = round(width * (0.036 if full else 0.07))
        if left < margin or right > width - margin or end > height - top - margin:
            raise ValueError(f"{name}: painted outside the rounded panel at {bounds}")
        if full and end - start < height * 0.85:
            raise ValueError(f"{name}: incomplete dashboard")
        if full:
            for index in range(5, 30):
                x = round(width * index / 33)
                stop = round(width * (index + 1) / 33)
                band = diff.crop((x, round(height * 0.1), stop, end))
                rows = bytes(band.getprojection()[1]).strip(b"\x00")
                gaps = [len(list(run)) for filled, run in groupby(rows) if not filled]
                if len(gaps) != 5 or (8 <= index < 25 and max(gaps) - min(gaps) > 3):
                    raise ValueError(f"{name}: unequal card gaps at x={x}..{stop - 1}: {gaps}")
        if not full and start > 1:
            raise ValueError(f"{name}: empty space above the first panel at {bounds}")
        if name in ("section-32", "section-64", "section-96") and end > height / 3:
            raise ValueError(f"{name}: oversized compact panel at {bounds}")
        if name == "section-65":
            if end > height / 3:
                raise ValueError(f"{name}: oversized CPU and media pair")
            gap = round(height * 0.184) - top
            if diff.crop((width // 3, gap, 2 * width // 3, gap + 1)).getbbox():
                raise ValueError(f"{name}: background leaked between CPU and media")
    print(f"{directory}: full, restored, seven sections and three combined views verified")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit("Pass one or more private dashboard capture directories")
    for folder in sys.argv[1:]:
        check(Path(folder))
