{ pkgs, khPalette, ... }:

let
  source = ./journal;
  emblem = pkgs.callPackage ../../theme/kingdom-hearts/workspace-emblem.nix { };
  fonts = pkgs.callPackage ../../pkgs/recollection-stock-typography { };
  japaneseFontSource = "https://raw.githubusercontent.com/google/fonts/007020cbb623b2369ec0606f3970178b4209ba29/ofl/mplus1code";
  japaneseFont = pkgs.fetchurl {
    url = "${japaneseFontSource}/MPLUS1Code%5Bwght%5D.ttf";
    hash = "sha256-/2hnjFvX6dnWq21X5DVaq+MPa4+L/5vVm69qeAfc/TY=";
  };
  japaneseFontLicense = pkgs.fetchurl {
    url = "${japaneseFontSource}/OFL.txt";
    hash = "sha256-BJceP87mCyRzlRUNk7Nhb2oLCSVyMyyWGHtHKXZVOrw=";
  };
  journal = pkgs.runCommand "librewolf-journal" {
    nativeBuildInputs = [ (pkgs.python3.withPackages (p: [ p.brotli p.fonttools ])) ];
  } ''
    mkdir "$out"
    cp ${source}/{index.html,reference.html,journal.css,journal.js} "$out/"
    cp --reflink=auto ${emblem} "$out/emblem.png"
    cp --reflink=auto ${fonts}/share/fonts/opentype/KHData.otf "$out/KHData.otf"
    cp --reflink=auto ${../../theme/kingdom-hearts/fonts/datascape-jp.woff2} "$out/DatascapeJP.woff2"
    python - ${japaneseFont} "$out" <<'PY'
    import sys
    from pathlib import Path
    from fontTools import subset
    from fontTools.ttLib import TTFont

    output = Path(sys.argv[2])
    with TTFont(output / "KHData.otf") as khdata, TTFont(output / "DatascapeJP.woff2") as datascape:
        stock_glyphs = khdata.getBestCmap() | datascape.getBestCmap()
    labels = "".join((output / page).read_text(encoding="utf-8") for page in ("index.html", "reference.html"))
    missing = {ord(character) for character in labels if character.isprintable()} - stock_glyphs.keys()

    with TTFont(sys.argv[1], recalcTimestamp=False) as font:
        extra = subset.Subsetter()
        extra.populate(unicodes=missing)
        extra.subset(font)
        assert set(font.getBestCmap() or {}) == missing
        font.flavor = "woff2"
        font.save(output / "JournalJP.woff2")
    PY
    mkdir -p "$out/share/doc/librewolf-journal"
    cp ${fonts}/share/doc/recollection-stock-typography/attribution.txt "$out/share/doc/librewolf-journal/"
    cp ${../../theme/kingdom-hearts/fonts/OFL-datascape-jp.txt} "$out/share/doc/librewolf-journal/OFL.txt"
    cp ${japaneseFontLicense} "$out/share/doc/librewolf-journal/OFL-MPLUS1Code.txt"
    cat > "$out/palette.css" <<'PALETTE'
    :root {
      --canvas: ${khPalette.lightCanvas};
      --ink: ${khPalette.lightTextActive};
      --rule: ${khPalette.lightRule};
      --focus: ${khPalette.border};
      --selection: ${khPalette.lightSelectBarStart};
      --selection-mid: ${khPalette.lightSelectBarMid};
      --strip: ${khPalette.lightDescStrip};
      --gold: ${khPalette.lightCursorGlow};
    }
    PALETTE
    set -o pipefail
    codeBytes=$(find -L "$out" -type f \( -name '*.html' -o -name '*.css' -o -name '*.js' \) -exec cat {} + | wc -c)
    assetBytes=$(cat "$out"/{KHData.otf,DatascapeJP.woff2,JournalJP.woff2,emblem.png} | wc -c)
    test "$codeBytes" -le 65536
    test "$assetBytes" -le 163840
  '';
in
{
  programs.librewolf = {
    enable = true;
    policies.SearchEngines = {
      Default = "DuckDuckGo";
    };
    settings = {
      "privacy.resistFingerprinting" = true;
      "privacy.clearOnShutdown_v2.cookiesAndStorage" = false;
    };
    profiles.default.settings = {
      "accessibility.typeaheadfind.manual" = true;
      "browser.ctrlTab.sortByRecentlyUsed" = false;
      "browser.startup.homepage" = "file://${journal}/index.html";
      "browser.startup.page" = 1;
    };
  };
}
