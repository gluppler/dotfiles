import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFont, ImageOps


def bitmap_font(source, menu):
    table = source.split("static const uint8_t builtin_font[] = {", 1)[1].split("};", 1)[0]
    data = bytearray.fromhex("".join(re.findall(r"0x([0-9a-fA-F]{2})", table)))
    if len(data) != 256 * 16:
        raise ValueError("Limine's built-in font is no longer CP437 8x16")
    for code in range(33, 127):
        glyph = Image.new("L", (160, 128))
        ImageDraw.Draw(glyph).text((80, 100), chr(code), font=menu, anchor="ms", fill=255)
        left, _, right, _ = glyph.getbbox()
        width = min(7, max(1, round((right - left) / 8)))
        ink = glyph.crop((left, 0, right, 128)).resize((width, 16), Image.Resampling.LANCZOS)
        cell = Image.new("1", (8, 16))
        cell.paste(ink.point(lambda value: 255 if value >= 120 else 0, "1"), ((8 - width) // 2, 0))
        if code == ord("0"):
            ImageDraw.Draw(cell).line((2, 9, 4, 6), fill=1)
        if code == ord("S"):
            cell = Image.frombytes("1", cell.size, bytes.fromhex("00 00 38 7c c6 c0 70 38 1c 06 c6 7c 38 00 00 00"))
        if code == ord("I"):
            for row in (2, 12):
                ImageDraw.Draw(cell).line((1, row, 5, row), fill=1)
        if cell.getbbox() is None:
            raise ValueError(f"Empty menu glyph {chr(code)}")
        data[16 * code:16 * (code + 1)] = cell.tobytes()
    return data


def backdrop(art, mask, emblem, fonts, language, canvas, ink):
    size = (2560, 1440)
    cloud = ImageOps.fit(art.crop((150, 290, 2130, 2100)).convert("L"), (1600, 1440))
    cloud = ImageOps.invert(ImageOps.autocontrast(cloud, cutoff=1))
    sky = ImageOps.colorize(cloud, "#68ade4", canvas)
    fade = Image.new("L", (sky.width, 1))
    fade.putdata([round(255 * min(1, max(0, (x - 440) / 905))) for x in range(sky.width)])
    page = Image.new("RGB", size, canvas)
    page.paste(sky, (960, 0), fade.resize(sky.size))
    portrait = art.crop((2320, 600, 3560, 2200)).convert("RGB")
    portrait = ImageEnhance.Brightness(portrait).enhance(1.08)
    portrait.putalpha(mask.getchannel("A"))
    portrait = portrait.crop(portrait.getbbox())
    portrait = ImageOps.contain(portrait, (918, 1284), Image.Resampling.LANCZOS)
    page.paste(portrait, (2516 - portrait.width, (1440 - portrait.height) // 2), portrait)
    crest = emblem.convert("RGBA")
    page.paste(crest, (38, 223), crest)
    draw = ImageDraw.Draw(page)
    japanese = language == "ja"
    caption = "起動構成" if japanese else "Boot Menu"
    face = "truetype/DatascapeJP.ttf" if japanese else "opentype/KHMenuBoldItalic.otf"
    label = ImageFont.truetype(fonts / face, 52)
    draw.text((518, 545), caption, font=label, anchor="mm", fill=ink, stroke_width=4, stroke_fill=canvas)
    return page


def main():
    _, gterm, wallpaper, mask_file, crest, font_dir, target, language, canvas, ink = sys.argv
    fonts = Path(font_dir)
    target = Path(target)
    menu = ImageFont.truetype(fonts / "opentype/KHMenu.otf", 120)
    bitmap = bitmap_font(Path(gterm).read_text(), menu)
    (target / "kh-menu.f16").write_bytes(bitmap)
    with Image.open(wallpaper) as art, Image.open(mask_file) as mask, Image.open(crest) as emblem:
        page = backdrop(art, mask, emblem, fonts, language, canvas, ink)
    page.save(target / "wallpaper.jpg", quality=91, subsampling=1, optimize=True)


if __name__ == "__main__":
    main()
