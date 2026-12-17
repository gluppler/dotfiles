import json
from pathlib import Path
from string import Template
import sys
from types import SimpleNamespace

from PIL import Image, ImageChops, ImageColor, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps


_, output, heart, crown, font_dir, language, palette, script, reveal, count, body_font = sys.argv
colors = SimpleNamespace(**json.loads(palette))
jp = language == "ja"
fonts = Path(font_dir)
out = Path(output)
paper = colors.paper
jp_face = ImageFont.truetype(fonts / "truetype/DatascapeJP.ttf", 104) if jp else None


def font(name, size):
    return ImageFont.truetype(fonts / "opentype" / f"{name}.otf", size)


def gradient(size, positions, shades):
    strip = Image.new("RGB", (1, size[1]))
    for a, b, start, end in zip(positions, positions[1:], shades, shades[1:]):
        shade = ImageOps.colorize(Image.linear_gradient("L"), start, end)
        strip.paste(shade.resize((1, b - a)), (0, a))
    return strip.resize(size)


def save(name, source, size, limit=64):
    picture = source.resize(size, Image.Resampling.LANCZOS)
    target = out / (name + ".png")
    if name == "heart":
        surface = Image.new("RGB", size, paper)
        surface.paste(picture, mask=picture.getchannel("A"))
        picture = surface.quantize(255, dither=Image.Dither.NONE)
    elif name == "lettering":
        alpha = picture.getchannel("A")
        picture = picture.convert("RGB").quantize(224, dither=Image.Dither.NONE)
        edge = list(ImageColor.getrgb(colors.titleStrokes[0]))
        picture.putpalette(picture.getpalette()[:672] + edge * 32)
        picture.paste(alpha.point(lambda v: 224 + round(v * 31 / 255)), mask=alpha.point(lambda v: 255 if v < 255 else 0))
        picture.info["transparency"] = bytes([255] * 224 + [round(v * 255 / 31) for v in range(32)])
    elif name == "credits":
        picture = picture.quantize(colors=256, dither=Image.Dither.NONE)
    if picture.mode == "P" and name != "lettering":
        key = picture.getpixel((0, 0))
        shade = picture.getpalette()[3 * key:3 * key + 3]
        if all(abs(a - b) <= 1 for a, b in zip(shade, ImageColor.getrgb(paper))):
            picture.info["transparency"] = key
    picture.save(target, optimize=True)
    if target.stat().st_size > limit * 1024:
        raise ValueError(f"{name} {target.stat().st_size} bytes exceeds {limit} KiB")


def cards():
    badge = gradient((1100, 976), (0, 192, 500, 810, 976), colors.badgeBlue)
    draw = ImageDraw.Draw(badge)
    draw.rounded_rectangle((4, 4, 1094, 970), 96, outline=colors.badgeEdge, width=12)
    draw.line((104, 6, 104, 968), colors.badgeRib, 26)
    draw.line((996, 6, 996, 968), colors.badgeRib, 26)
    mark = Image.open("mark.png").convert("RGBA")
    badge.paste(mark, ((1100 - mark.width) // 2, 112), mark)
    draw.text((550, 832), "N I X O S", font=font("KHData", 108), anchor="mm", fill=paper)
    mask = Image.new("L", badge.size)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, 1098, 974), 96, fill=255)
    badge.putalpha(mask)
    save("badge", badge, badge.size)

    word = Image.new("RGB", (2840, 350), paper)
    draw = ImageDraw.Draw(word)
    face = font("KHData", 264)
    x = (word.width - face.getlength("RE:COLLECTION") - 12 * 18) / 2
    for letter in "RE:COLLECTION":
        draw.text((x, 182), letter, font=face, anchor="lm", fill=colors.wordmarkColon if letter == ":" else colors.wordmarkInk)
        x += face.getlength(letter) + 18
    save("wordmark", word, (2400, 230))

    page = Image.new("RGB", (3320, 1600), paper)
    draw = ImageDraw.Draw(page)
    for y in (48, 1546):
        draw.line((40, y, 3280, y), colors.creditsRule, 8)
        for x in (90, 3230):
            draw.polygon([(x - 70, y), (x, y - 14), (x + 70, y), (x, y + 14)], colors.creditsDiamond)
    heading = font("KHMenu", 138)
    note_face = font("KHMenu", 104)
    for y, title, note, label, names in (
        (228, "NixOS", "The NixOS Project  /  Nixpkgs contributors",
         "開発参加", "NixOS Project  /  Nixpkgs"),
        (672, "Kingdom Hearts Re:Collection", "Icons and typefaces by Televo",
         "アイコンと", "Fonts  /  Televo"),
        (1116, "Kingdom Hearts", "Original series by Disney and Square Enix",
         "世界の作り手", "Disney  /  Square Enix"),
    ):
        draw.text((172, y), title, font=heading, fill=colors.creditsTitle)
        x = 172
        if jp:
            draw.text((x, y + 166), label, font=jp_face, fill=colors.creditsNote)
            x += jp_face.getlength(label) + 40
        draw.text((x, y + 166), names if jp else note, font=note_face, fill=colors.creditsNote)
    save("credits", page, page.size)


def contours(mask, start):
    half = mask.crop((0, 0, mask.width // 2, mask.height)).point(lambda v: 255 if v > 125 else 0)
    if not half.getpixel(start):
        raise ValueError("Empty outline in the KH II heart")
    ImageDraw.floodfill(half, start, 128)
    half = half.point(lambda v: 255 if v == 128 else 0).filter(ImageFilter.GaussianBlur(3))
    half = half.point(lambda v: (v - 104) * 5)
    mask.paste(half)
    mask.paste(ImageOps.mirror(half), (half.width, 0))
    return mask


def title():
    emblem = Image.open(heart).convert("RGBA")
    emblem = emblem.crop(emblem.getbbox())
    light = emblem.convert("L")
    arc = contours(light.point(lambda v: (65 - v) * 11), (45, 71))
    blue = emblem.getchannel("B").point(lambda v: (v - 242) * 21)
    edges = ImageChops.darker(blue, light.point(lambda v: (250 - v) * 10))
    edges = ImageChops.multiply(edges, emblem.getchannel("A"))
    edges = edges.filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MaxFilter(5))
    edges = contours(edges.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9)), (150, 70))
    pillars = ImageDraw.Draw(edges)
    for side in (-1, 1):
        pillars.polygon([(211 + x * side, y) for x, y in (
            (4, 4), (38, 28), (60, 85), (70, 286), (47, 390), (18, 454), (4, 474))], 255)
    shape = ImageChops.lighter(arc, edges)
    size = (1378, 1110)
    shape = shape.resize(size, Image.Resampling.LANCZOS).point(lambda v: (v - 85) * 3)
    edges = edges.resize(size, Image.Resampling.LANCZOS)
    tint = gradient(size, (0, 551, size[1]), colors.heartBlue)
    silver = gradient(size, (0, 579, size[1]), colors.heartSilver)
    emblem = Image.composite(tint, silver, edges)
    emblem.putalpha(shape)
    pin = Image.open(crown).convert("RGBA").resize((271, 213), Image.Resampling.LANCZOS)
    emblem.alpha_composite(ImageEnhance.Color(pin).enhance(0.32), (555, 14))
    save("heart", emblem, emblem.size)

    page = Image.new("RGBA", (3520, 840))
    draw = ImageDraw.Draw(page)
    face = font("KHTitle", 362)
    pos = (1760, 370)
    for stroke, color in zip((28, 20, 10), colors.titleStrokes):
        draw.text(pos, "Kingdom Hearts", font=face, anchor="mm", stroke_width=stroke, fill=color)
    ink = Image.new("L", page.size)
    ImageDraw.Draw(ink).text(pos, "Kingdom Hearts", font=face, anchor="mm", fill=255)
    foil = gradient(page.size, (0, 204, 330, 368, 374, 510, 580, 840), colors.titleFoil)
    page.paste(foil, mask=ink)
    save("lettering", page, (2780, 496), 256)

    imprint = Image.new("RGBA", (1300, 160))
    draw = ImageDraw.Draw(imprint)
    draw.text((516, 84), "NixOS", font=font("KHMenuBold", 124), anchor="rm", fill=colors.imprintInk)
    draw.ellipse((560, 18, 612, 70), outline=colors.imprintKey, width=16)
    draw.line((586, 68, 586, 136), colors.imprintKey, 14)
    draw.line((592, 114, 618, 114), colors.imprintKey, 14)
    draw.text((674, 84), "RE:COLLECTION", font=font("KHData", 66), anchor="lm", fill=colors.imprintMark)
    save("imprint", imprint, (1150, 136))

    credit = Image.new("RGBA", (1180, 236))
    draw = ImageDraw.Draw(credit)
    draw.text((538, 48), "TYPE  &  ICONS", font=font("KHMenuBold", 90), anchor="mm", fill=colors.creditRole)
    draw.line((0, 108, 1178, 108), colors.creditRule, 6)
    draw.text((538, 178), "T E L E V O", font=font("KHData", 106), anchor="mm", fill=colors.creditName)
    save("credit", credit, (1062, 201))


def closeups():
    crops = {
        0: ((78, 840, 853, 1560), (147, 74, 992, 651)),
        1: ((320, 730, 1583, 1605), (265, 298, 1523, 1118)),
        4: ((70, 387, 523, 821), (96, 0, 581, 357)),
        5: ((0, 142, 259, 311), (14, 0, 257, 156)),
    }
    for file in out.glob("pencil-*.png"):
        index = int(file.stem.split("-")[1])
        with Image.open(file) as art:
            save(file.stem, art, art.size, 256)
            for name, box in zip(("lower", "upper"), crops[index]):
                detail = art.crop(box).convert("RGB")
                mask = Image.new("L", detail.size)
                edge = round(min(detail.size) * 0.06)
                ImageDraw.Draw(mask).rectangle((edge, edge, detail.width - edge, detail.height - edge), fill=255)
                detail = Image.composite(detail, Image.new("RGB", detail.size, paper),
                                         mask.filter(ImageFilter.GaussianBlur(edge / 2)))
                save(f"{name}-{index}", detail.quantize(40, dither=Image.Dither.NONE), detail.size, 160)


for file in out.glob("plate-*.png"):
    with Image.open(file) as art:
        figure = art.convert("RGB")
    wash = Image.linear_gradient("L").point(lambda v: (v - 182) * 3).resize(figure.size)
    figure.paste(paper, box=(0, 0, *figure.size), mask=wash)
    figure = Image.blend(Image.new("RGB", figure.size, paper), figure, 0.78)
    save(file.stem, figure.quantize(256, dither=Image.Dither.NONE), figure.size, 640)

if (out / "pencil-0.png").exists():
    cards()
    closeups()
title()

paper_rgb = ", ".join(str(channel / 255) for channel in ImageColor.getrgb(paper))
ink_rgb = ", ".join(map(str, colors.promptInk))
rendered = Template(Path(script).read_text()).substitute(
    paper=paper_rgb, prompt_ink=ink_rgb, reveal=reveal, count=count, font=body_font,
)
(out / "kingdom-hearts.script").write_text(rendered)
