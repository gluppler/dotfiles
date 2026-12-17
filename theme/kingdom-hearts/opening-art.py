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
jp_face = ImageFont.truetype(fonts / "truetype/DatascapeJP.ttf", 52) if jp else None


def font(name, size):
    return ImageFont.truetype(fonts / "opentype" / f"{name}.otf", size)


def gradient(size, positions, shades):
    strip = Image.new("RGB", (1, size[1]))
    for a, b, start, end in zip(positions, positions[1:], shades, shades[1:]):
        shade = ImageOps.colorize(Image.linear_gradient("L"), start, end)
        strip.paste(shade.resize((1, b - a)), (0, a))
    return strip.resize(size)


def save(name, source, size):
    picture = source.resize(size, Image.Resampling.LANCZOS)
    target = out / (name + ".png")
    if name == "heart":
        surface = Image.new("RGB", size, paper)
        surface.paste(picture, mask=picture.getchannel("A"))
        picture = surface.quantize(255, dither=Image.Dither.NONE)
        picture.info["transparency"] = picture.getpixel((0, 0))
    elif name in ("lettering", "credits"):
        picture = picture.quantize(colors=256, dither=Image.Dither.NONE)
    picture.save(target, optimize=True)
    if target.stat().st_size > 65536:
        raise ValueError(f"{name} exceeds 64 KiB")


def cards():
    badge = gradient((550, 488), (0, 96, 250, 405, 488), colors.badgeBlue)
    draw = ImageDraw.Draw(badge)
    draw.rounded_rectangle((2, 2, 547, 485), 48, outline=colors.badgeEdge, width=6)
    draw.line((52, 3, 52, 484), colors.badgeRib, 13)
    draw.line((498, 3, 498, 484), colors.badgeRib, 13)
    mark = Image.open("mark.png").convert("RGBA")
    badge.paste(mark, ((550 - mark.width) // 2, 56), mark)
    draw.text((275, 416), "N I X O S", font=font("KHData", 54), anchor="mm", fill=paper)
    mask = Image.new("L", badge.size)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, 549, 487), 48, fill=255)
    badge.putalpha(mask)
    save("badge", badge, (440, 390))

    word = Image.new("RGB", (1420, 175), paper)
    draw = ImageDraw.Draw(word)
    face = font("KHData", 132)
    x = (word.width - face.getlength("RE:COLLECTION") - 12 * 9) / 2
    for letter in "RE:COLLECTION":
        draw.text((x, 91), letter, font=face, anchor="lm", fill=colors.wordmarkColon if letter == ":" else colors.wordmarkInk)
        x += face.getlength(letter) + 9
    save("wordmark", word, (1250, 120))

    page = Image.new("RGB", (1660, 800), paper)
    draw = ImageDraw.Draw(page)
    for y in (24, 773):
        draw.line((20, y, 1640, y), colors.creditsRule, 4)
        for x in (45, 1615):
            draw.polygon([(x - 35, y), (x, y - 7), (x + 35, y), (x, y + 7)], colors.creditsDiamond)
    heading = font("KHMenu", 69)
    note_face = font("KHMenu", 52)
    for y, title, note, label, names in (
        (114, "NixOS", "The NixOS Project  /  Nixpkgs contributors",
         "開発参加", "NixOS Project  /  Nixpkgs"),
        (336, "Kingdom Hearts Re:Collection", "Icons and typefaces by Televo",
         "アイコンと", "Fonts  /  Televo"),
        (558, "Kingdom Hearts", "Original series by Disney and Square Enix",
         "世界の作り手", "Disney  /  Square Enix"),
    ):
        draw.text((86, y), title, font=heading, fill=colors.creditsTitle)
        x = 86
        if jp:
            draw.text((x, y + 83), label, font=jp_face, fill=colors.creditsNote)
            x += jp_face.getlength(label) + 20
        draw.text((x, y + 83), names if jp else note, font=note_face, fill=colors.creditsNote)
    save("credits", page, (1420, 684))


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
    shape = shape.filter(ImageFilter.GaussianBlur(0.85))
    tint = gradient(emblem.size, (0, 238, emblem.height), colors.heartBlue)
    silver = gradient(emblem.size, (0, 250, emblem.height), colors.heartSilver)
    emblem = Image.composite(tint, silver, edges)
    emblem.putalpha(shape)
    pin = Image.open(crown).convert("RGBA").resize((83, 92))
    emblem.alpha_composite(ImageEnhance.Color(pin).enhance(0.32), (170, 6))
    save("heart", emblem, (644, 519))

    page = Image.new("RGBA", (1760, 420))
    draw = ImageDraw.Draw(page)
    face = font("KHTitle", 181)
    pos = (880, 185)
    for stroke, color in zip((14, 10, 5), colors.titleStrokes):
        draw.text(pos, "Kingdom Hearts", font=face, anchor="mm", stroke_width=stroke, fill=color)
    ink = Image.new("L", page.size)
    ImageDraw.Draw(ink).text(pos, "Kingdom Hearts", font=face, anchor="mm", fill=255)
    foil = gradient(page.size, (0, 102, 165, 184, 187, 255, 290, 420), colors.titleFoil)
    page.paste(foil, mask=ink)
    save("lettering", page, (1540, 275))

    imprint = Image.new("RGBA", (650, 80))
    draw = ImageDraw.Draw(imprint)
    draw.text((258, 42), "NixOS", font=font("KHMenuBold", 62), anchor="rm", fill=colors.imprintInk)
    draw.ellipse((280, 9, 306, 35), outline=colors.imprintKey, width=8)
    draw.line((293, 34, 293, 68), colors.imprintKey, 7)
    draw.line((296, 57, 309, 57), colors.imprintKey, 7)
    draw.text((337, 42), "RE:COLLECTION", font=font("KHData", 33), anchor="lm", fill=colors.imprintMark)
    save("imprint", imprint, (610, 72))

    credit = Image.new("RGBA", (590, 118))
    draw = ImageDraw.Draw(credit)
    draw.text((269, 24), "TYPE  &  ICONS", font=font("KHMenuBold", 45), anchor="mm", fill=colors.creditRole)
    draw.line((0, 54, 589, 54), colors.creditRule, 3)
    draw.text((269, 89), "T E L E V O", font=font("KHData", 53), anchor="mm", fill=colors.creditName)
    save("credit", credit, (550, 104))


def bands():
    image = Image.new("RGBA", (1920, 222))
    draw = ImageDraw.Draw(image)
    for y, shades, rule, swatch in (
        (12, colors.startupBand, colors.startupRule, colors.startupSwatch),
        (119, colors.diagnosticBand, colors.diagnosticRule, colors.diagnosticSwatch),
    ):
        band = gradient((70, 1000), (0, 480, 1000), shades).transpose(Image.Transpose.ROTATE_90)
        band.putalpha(Image.linear_gradient("L").resize((70, 1000)).transpose(Image.Transpose.ROTATE_90))
        image.alpha_composite(band, (920, y))
        draw.line((44, y + 70, 1919, y + 70), rule, 3)
        draw.rectangle((44, y, 126, y + 70), swatch)
    glow = ImageOps.colorize(Image.radial_gradient("L"), colors.startupGlowCore, colors.startupGlowEdge,
                             mid=colors.startupGlowMid, midpoint=95, whitepoint=213)
    image.paste(glow.resize((75, 63)), (48, 16))
    face = font("KHMenuBold", 56)
    draw.text((152, 49), "起動中" if jp else "S T A R T   U P",
              font=jp_face or face, anchor="lm", fill=colors.startupLabel)
    draw.text((152, 156), "E S C", font=face, anchor="lm", fill=colors.diagnosticLabel)
    draw.text((403, 156), "診断" if jp else "L O G S",
              font=jp_face or face, anchor="lm", fill=colors.diagnosticLabel)
    save("bands", image, image.size)


def closeups():
    crops = {
        0: ((41, 441, 448, 819), (77, 39, 521, 342)),
        1: ((128, 292, 633, 642), (106, 119, 609, 447)),
        4: ((70, 387, 523, 821), (96, 0, 581, 357)),
        5: ((0, 142, 259, 311), (14, 0, 257, 156)),
    }
    for file in out.glob("pencil-*.png"):
        index = int(file.stem.split("-")[1])
        with Image.open(file) as art:
            for name, box in zip(("lower", "upper"), crops[index]):
                detail = art.crop(box).convert("RGB")
                mask = Image.new("L", detail.size)
                ImageDraw.Draw(mask).rectangle((24, 0, detail.width - 24, detail.height), fill=255)
                detail = Image.composite(detail, Image.new("RGB", detail.size, paper),
                                         mask.filter(ImageFilter.GaussianBlur(11)))
                save(f"{name}-{index}", detail.quantize(40, dither=Image.Dither.NONE), detail.size)


for file in out.glob("plate-*.png"):
    with Image.open(file) as art:
        figure = art.convert("RGB")
    wash = Image.linear_gradient("L").point(lambda v: (v - 182) * 3).resize(figure.size)
    figure.paste(paper, box=(0, 0, *figure.size), mask=wash)
    figure.quantize(256, dither=Image.Dither.NONE).save(file, optimize=True)
    if file.stat().st_size > 262144:
        raise ValueError(f"{file.name} exceeds 256 KiB")

if (out / "pencil-0.png").exists():
    cards()
    closeups()
title()
bands()

paper_rgb = ", ".join(str(channel / 255) for channel in ImageColor.getrgb(paper))
ink_rgb = ", ".join(map(str, colors.promptInk))
rendered = Template(Path(script).read_text()).substitute(
    paper=paper_rgb, prompt_ink=ink_rgb, reveal=reveal, count=count, font=body_font,
)
(out / "kingdom-hearts.script").write_text(rendered)
