import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps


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


def backdrop(art, fonts, language, canvas, ink, gold):
    size = (2560, 1440)
    image = ImageOps.fit(art.convert("RGB"), size, Image.Resampling.LANCZOS)
    fade = Image.new("L", (size[0], 1))
    fade.putdata([round(255 * min(1, max(0, (x - 1504) / 625))) for x in range(size[0])])
    page = Image.new("RGB", size, canvas)
    page.paste(image, mask=fade.resize(size))
    draw = ImageDraw.Draw(page)
    title = ImageFont.truetype(fonts / "opentype/KHTitle.otf", 92)
    draw.text((184, 312), "Kingdom Hearts", font=title, anchor="ls", fill=ink)
    japanese = language == "ja"
    caption = "起動構成" if japanese else "Boot Menu"
    face = "truetype/DatascapeJP.ttf" if japanese else "opentype/KHMenu.otf"
    label = ImageFont.truetype(fonts / face, 42)
    draw.text((184, 448), caption, font=label, anchor="ls", fill=ink)
    start = round(222 + draw.textlength(caption, font=label))
    draw.line((start, 432, 1008, 432), fill=gold, width=3)
    draw.polygon(((1017, 422), (1027, 432), (1017, 442), (1007, 432)), fill=gold)
    return page


def main():
    _, gterm, wallpaper, font_dir, target, language, *colors = sys.argv
    fonts = Path(font_dir)
    target = Path(target)
    menu = ImageFont.truetype(fonts / "opentype/KHMenu.otf", 120)
    bitmap = bitmap_font(Path(gterm).read_text(), menu)
    (target / "kh-menu.f16").write_bytes(bitmap)
    with Image.open(wallpaper) as art:
        page = backdrop(art, fonts, language, *colors)
    page.save(target / "wallpaper.jpg", quality=95, subsampling=0, optimize=True)


if __name__ == "__main__":
    main()
