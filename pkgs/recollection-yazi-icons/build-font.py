import argparse
import io
import json
from pathlib import Path

from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import newTable
from fontTools.ttLib.tables.sbixGlyph import Glyph
from fontTools.ttLib.tables.sbixStrike import Strike
from PIL import Image


def build_font(icons, images, output):
    family = "ReCollection File Icons"
    font = FontBuilder(1000, isTTF=True)
    font.font.recalcTimestamp = False
    font.setupHead(created=3764707200, modified=3764707200)
    names = [".notdef", *icons]
    font.setupGlyphOrder(names)
    font.setupCharacterMap({ord(icon["glyph"]): role for role, icon in icons.items()})
    font.setupGlyf({name: TTGlyphPen(None).glyph() for name in names})
    font.setupHorizontalMetrics({name: (640, 0) for name in names})
    font.setupHorizontalHeader(ascent=820, descent=-180)
    font.setupNameTable({
        "familyName": family,
        "styleName": "Regular",
        "psName": "ReCollectionFileIcons-Regular",
        "fullName": family + " Regular",
        "manufacturer": "Televo",
    })
    font.setupOS2(sTypoAscender=820, sTypoDescender=-180, usWinAscent=820, usWinDescent=180)
    font.setupPost(isFixedPitch=1)
    bitmaps = newTable("sbix")
    masters = {}
    for role in icons:
        with Image.open(images / f"{role}.png") as source:
            rgba = source.convert("RGBA")
            bounds = rgba.getchannel("A").getbbox()
            if bounds is None:
                raise ValueError(f"Transparent Re:Collection icon for {role}")
            masters[role] = rgba.crop(bounds)
    bitmaps.strikes = {}
    for size in (14, 16, 20, 24, 28, 32):
        strike = Strike(ppem=size, resolution=72)
        strike.glyphs[".notdef"] = Glyph(glyphName=".notdef")
        for role, master in masters.items():
            icon = master.copy()
            icon.thumbnail((round(.68 * size), round(.85 * size)), Image.Resampling.LANCZOS)
            png = io.BytesIO()
            icon.save(png, format="PNG", optimize=True)
            strike.glyphs[role] = Glyph(
                glyphName=role, graphicType="png ", imageData=png.getvalue(),
                originOffsetX=max(0, (round(.64 * size) - icon.width) // 2),
                originOffsetY=round(-.1 * size),
            )
        bitmaps.strikes[size] = strike
    font.font["sbix"] = bitmaps
    font.save(output)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("manifest", type=Path)
    parser.add_argument("images", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    build_font(json.loads(args.manifest.read_text()), args.images, args.output)


if __name__ == "__main__":
    main()
