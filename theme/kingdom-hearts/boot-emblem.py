import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps


def crest(heart, crown, fonts, canvas):
    width, height = 1920, 1080
    page = Image.new("RGBA", (width, height))
    heart = ImageOps.contain(heart, (1010, 1010), Image.Resampling.LANCZOS)
    silver = ImageOps.colorize(heart.convert("L"), "#455974", "#e9f9ff")
    silver.putalpha(heart.getchannel("A"))
    page.alpha_composite(silver, ((width - heart.width) // 2, 36))
    crown = ImageOps.contain(crown, (190, 190), Image.Resampling.LANCZOS)
    page.alpha_composite(crown, ((width - crown.width) // 2, 48))
    text = "Kingdom Hearts"
    title = ImageFont.truetype(fonts / "KHTitle.otf", 195)
    pos = (width // 2, 420)
    draw = ImageDraw.Draw(page)
    for weight, color in ((19, canvas), (14, "#248ad4"), (9, "#163a62"), (3, "#e6fcff")):
        draw.text(pos, text, font=title, anchor="mm", stroke_width=weight, fill=color)
    letters = Image.new("L", page.size)
    ImageDraw.Draw(letters).text(pos, text, font=title, anchor="mm", fill=255)
    foil = Image.new("RGB", (1, height))
    stops = [(0, "#264766"), (266, "#6e8fae"), (399, "#f2ffff"), (414, "#d2ecff"),
             (417, "#4085c6"), (507, "#81c8ee"), (585, "#e0faff"), (height, "#f8ffff")]
    for (y, start), (end, stop) in zip(stops, stops[1:]):
        shade = ImageOps.colorize(Image.linear_gradient("L"), start, stop)
        foil.paste(shade.resize((1, end - y)), (0, y))
    page.paste(foil.resize(page.size), mask=letters)
    return page


if __name__ == "__main__":
    _, heart, crown, fonts, canvas, output = sys.argv
    with Image.open(heart) as base, Image.open(crown) as pin:
        mark = crest(base.convert("RGBA"), pin.convert("RGBA"), Path(fonts), canvas)
    output = Path(output)
    output.mkdir()
    mark.resize((1440, 810), Image.Resampling.LANCZOS).save(output / "menu.png")
    small = mark.resize((960, 540), Image.Resampling.LANCZOS)
    small.quantize(colors=256, dither=Image.Dither.NONE).save(output / "gallery.png", optimize=True)
