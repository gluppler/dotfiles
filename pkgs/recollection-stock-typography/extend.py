import base64
import hashlib
from io import BytesIO
from pathlib import Path
import re
from urllib.request import urlopen

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "theme/kingdom-hearts/fonts/datascape-jp.woff2"


def build(source, characters):
    with TTFont(BytesIO(source), recalcTimestamp=False) as font:
        keep = subset.Subsetter()
        keep.populate(unicodes=characters)
        keep.subset(font)
        instantiateVariableFont(font, {"wght": 500}, inplace=True)
        if missing := characters - font.getBestCmap().keys():
            raise ValueError(f"Missing glyphs for {''.join(map(chr, sorted(missing)))}")
        font.flavor = "woff2"
        output = BytesIO()
        font.save(output)
    license_size = OUTPUT.with_name("OFL-datascape-jp.txt").stat().st_size
    if len(output.getvalue()) + license_size > 48 * 1024:
        raise ValueError("Japanese subset and license exceed 48 KiB")
    return output.getvalue()


def extend():
    with TTFont(OUTPUT) as current:
        existing = set(current.getBestCmap())
    files = [*sorted((ROOT / "config/quickshell").glob("*.qml")),
             ROOT / "modules/system/kh-boot.nix", ROOT / "modules/system/vpn.nix"]
    characters = {ord(c) for file in files for c in re.findall(
        r"[\u3000-\u30ff\u3400-\u9fff]", file.read_text(encoding="utf-8"))}
    if characters <= existing:
        return
    pins = (ROOT / "config/librewolf/default.nix").read_text(encoding="utf-8")
    directory = re.search(r'japaneseFontSource = "(https://raw\.githubusercontent\.com/google/fonts/[\da-f]{40}/ofl/mplus1code)";', pins)[1]
    digest = re.search(r'japaneseFont = pkgs.fetchurl \{[^;]+;\s*hash = "sha256-(.*?)";', pins)[1]
    with urlopen(directory + "/MPLUS1Code%5Bwght%5D.ttf", timeout=30) as response:
        source = response.read()
    if hashlib.sha256(source).digest() != base64.b64decode(digest):
        raise ValueError("M PLUS 1 Code did not match the Journal pin")
    OUTPUT.write_bytes(build(source, existing | characters))


if __name__ == "__main__":
    extend()
