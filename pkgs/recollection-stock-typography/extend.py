import argparse
import base64
import hashlib
from io import BytesIO
from pathlib import Path
import re
from urllib.request import urlopen

from fontTools import subset
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "theme/kingdom-hearts/fonts/datascape-jp.woff2"
TYPING_GLYPHS = (
    " \u00a0\u3000漢字"
    "あいうえおかきくけこさしすせそたちつてとなにぬねのはひふへほまみむめもやゆよらりるれろわをんっゃゅょ"
    "アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワヲンッャュョ"
)
UNUSED_GLYPHS = {ord(c) for c in "\u2581\u2582\u2583\u2588\u2591"}
SUBSET_OPTIONS = dict(
    hinting=False,
    layout_features=[],
    drop_tables=["GPOS", "GSUB", "GDEF", "DSIG", "BASE", "vhea", "vmtx"],
)


def harmonize(font: TTFont, family: str, ps_name: str) -> None:
    glyf = font["glyf"]
    hmtx = font["hmtx"]
    glyph_set = font.getGlyphSet()
    for gname in list(font.getGlyphOrder()):
        glyph = glyf[gname]
        adv, lsb = hmtx[gname]
        if glyph.numberOfContours <= 0:
            hmtx[gname] = (int(round(adv * 1.06)), int(round(lsb * 1.06)))
            continue
        pen = TTGlyphPen(glyph_set)
        tpen = TransformPen(pen, (1.06, 0, 0, 0.88, 0, 26))
        glyph_set[gname].draw(tpen)
        new_glyph = pen.glyph()
        glyf[gname] = new_glyph
        new_lsb = new_glyph.xMin if hasattr(new_glyph, "xMin") else int(round(lsb * 1.06))
        hmtx[gname] = (int(round(adv * 1.06)), new_lsb)
    font["hhea"].ascent = 1050
    font["hhea"].descent = -150
    font["hhea"].lineGap = 250
    os2 = font["OS/2"]
    os2.sTypoAscender = 800
    os2.sTypoDescender = -150
    os2.sTypoLineGap = 250
    os2.usWinAscent = 1050
    os2.usWinDescent = 150
    os2.sxHeight = 600
    os2.sCapHeight = 710
    os2.usWeightClass = 800
    names = font["name"]
    names.names = [r for r in names.names if r.nameID not in (1, 2, 3, 4, 6, 16, 17, 18, 21, 22)]
    for name_id, value in ((1, family), (2, "Regular"), (3, ps_name), (4, family), (6, ps_name), (16, family), (17, "Regular")):
        names.setName(value, name_id, 3, 1, 0x0409)


def build(source: bytes, characters: set[int]) -> bytes:
    with TTFont(BytesIO(source), recalcTimestamp=False) as font:
        keep = subset.Subsetter(subset.Options(**SUBSET_OPTIONS))
        keep.populate(unicodes=characters)
        keep.subset(font)
        if missing := characters - (font.getBestCmap() or {}).keys():
            raise ValueError(f"Missing glyphs for {''.join(map(chr, sorted(missing)))}")
        harmonize(font, "Datascape JP", "DatascapeJP-Regular")
        font.flavor = "woff2"
        output = BytesIO()
        font.save(output)
    license_size = OUTPUT.with_name("OFL-datascape-jp.txt").stat().st_size
    if len(output.getvalue()) + license_size > 72 * 1024:
        raise ValueError("Japanese subset and license exceed 72 KiB")
    return output.getvalue()


def fetch_pinned_source() -> bytes:
    pins = (ROOT / "config/librewolf/default.nix").read_text(encoding="utf-8")
    directory = re.search(
        r'japaneseFontSource = "(https://raw\.githubusercontent\.com/google/fonts/[\da-f]{40}/ofl/lineseedjp)";',
        pins,
    )[1]
    digest = re.search(r'japaneseFont = pkgs\.fetchurl \{[^;]+;\s*hash = "sha256-(.*?)";', pins)[1]
    with urlopen(directory + "/LINESeedJP-ExtraBold.ttf", timeout=30) as response:
        source = response.read()
    if hashlib.sha256(source).digest() != base64.b64decode(digest):
        raise ValueError("LINE Seed JP ExtraBold did not match the Journal pin")
    return source


def extend(rebuild: bool = False) -> None:
    with TTFont(OUTPUT) as current:
        existing = set(current.getBestCmap()) - UNUSED_GLYPHS
    files = [
        *sorted((ROOT / "config/quickshell").glob("*.qml")),
        ROOT / "config/language/en.json",
        ROOT / "modules/system/kh-boot.nix",
        ROOT / "modules/system/vpn.nix",
    ]
    characters = {
        ord(c)
        for file in files
        for c in re.findall(r"[\u3000-\u30ff\u3400-\u9fff]", file.read_text(encoding="utf-8"))
    }
    characters.update(map(ord, TYPING_GLYPHS))
    if not rebuild and characters <= existing:
        return
    OUTPUT.write_bytes(build(fetch_pinned_source(), existing | characters))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--rebuild", action="store_true")
    extend(rebuild=parser.parse_args().rebuild)
