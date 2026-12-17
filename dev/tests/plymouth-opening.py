from pathlib import Path
import sys

from PIL import Image, ImageChops, ImageStat


size = tuple(map(int, sys.argv[1].split("x")))
output = Path(sys.argv[2]) / sys.argv[1]
output.mkdir()

if size == (3840, 2160):
    directory = Path(sys.argv[3])
    assert not (directory / "bands.png").exists()
    for name, dimensions in (
        ("lettering", (2780, 496)), ("heart", (1378, 1110)),
        ("plate-0", (1240, 1600)), ("plate-1", (1625, 2060)),
    ):
        with Image.open(directory / f"{name}.png") as image:
            assert image.width >= dimensions[0] and image.height >= dimensions[1], name
    for pattern in ("credits", "lower-*", "upper-*", "pencil-*", "plate-*"):
        for path in directory.glob(pattern + ".png"):
            with Image.open(path) as image:
                assert image.convert("RGBA").getpixel((0, 0))[3] == 0, path.name


def frame(name):
    data = Path(name).read_bytes()
    assert len(data) == size[0] * size[1] * 4
    picture = Image.frombytes("RGB", size, data, "raw", "BGRX")
    if name not in ("held", "resumed", "still", "still-end"):
        picture.save(output / f"{name}.png")
    return picture


def region(image, left, top, right, bottom):
    return image.crop(tuple(round(n * size[0] / 1920) for n in (left, top, right, bottom)))


def darkest(image):
    return image.convert("L").getextrema()[0]


def bounds(image):
    return image.convert("L").point(lambda v: 255 if v < 240 else 0).getbbox()


for name, width, height in (("badge", 525, 465), ("wordmark", 1150, 78), ("credits", 1660, 790)):
    left, top, right, bottom = bounds(frame(name))
    scale = size[0] / 1920
    assert abs(left + right - size[0]) < 36 * scale, name
    assert abs(top + bottom - size[1]) < 42 * scale, name
    assert abs((right - left) / scale - width) < 65, name
    assert abs((bottom - top) / scale - height) < 55, name

for name in ("lower", "upper"):
    start, end = frame(name), frame(name + "-end")
    assert 110 < darkest(start) < 225, (name, darkest(start))
    assert darkest(region(start, 0, 0, 265, 1080)) > 248, name
    offset = round((145 if name == "lower" else 162) * 27 / 72 * size[0] / 1920)
    def diff(shift):
        delta_x, delta_y = (0, shift) if name == "lower" else (shift, 0)
        moved = ImageChops.offset(start, delta_x, delta_y)
        delta = region(ImageChops.difference(moved, end), 180, 180, 1700, 920)
        return sum(ImageStat.Stat(delta).mean)
    assert min(diff(d) for d in range(offset - 1, offset + 2)) < diff(0) * .10, name

heart = frame("heart")
assert darkest(region(heart, 0, 0, 285, 700)) > 245
assert darkest(region(heart, 300, 100, 1030, 700)) < 234
letters = frame("lettering")
assert darkest(region(letters, 0, 200, 285, 600)) < 200
title, alternate = frame("title"), frame("alternate")
assert darkest(region(title, 100, 200, 1250, 500)) < 40
for picture in (title, alternate):
    assert darkest(region(picture, 0, 860, 1120, 1080)) > 245, "Unexpected startup or Escape strip"
    if size == (3840, 2160):
        assert darkest(picture.crop((2830, 0, 3840, 150))) > 245
        assert darkest(picture.crop((3800, 0, 3840, 2160))) > 245
shutdown = frame("shutdown")
assert darkest(region(shutdown, 100, 200, 1250, 500)) < 40
assert darkest(region(shutdown, 0, 845, 1120, 1080)) > 245
right = (1420, 100, 1910, 870)
assert darkest(region(letters, *right)) > darkest(region(frame("colour"), *right)) > darkest(region(title, *right))
assert darkest(region(alternate, *right)) < 140
assert ImageChops.difference(region(title, *right), region(alternate, *right)).getbbox()
for name in ("held", "resumed", "still", "still-end"):
    assert not ImageChops.difference(title, frame(name)).getbbox(), name

password, question = frame("password"), frame("question")
for prompt in (password, question):
    left, top, right, bottom = bounds(prompt)
    assert top > .4 * size[1] and bottom < .6 * size[1] and right < .5 * size[0]
    assert darkest(region(prompt, 100, 435, 920, 535)) < 100
    assert darkest(region(prompt, 100, 540, 920, 630)) < 100
assert ImageChops.difference(password, question).getbbox()
print("Opening cards, pans, title, two illustrations, prompts and still verified at", size)
