{ config, lib, pkgs, khPalette, ... }:

let
  source = ./journal;
  emblem = pkgs.callPackage ../../theme/kingdom-hearts/workspace-emblem.nix { };
  fonts = pkgs.callPackage ../../pkgs/recollection-stock-typography { };
  japaneseFontSource = "https://raw.githubusercontent.com/google/fonts/97b86ff6f36da243cc5de16185f9e82eebec2970/ofl/lineseedjp";
  japaneseFont = pkgs.fetchurl {
    url = "${japaneseFontSource}/LINESeedJP-ExtraBold.ttf";
    hash = "sha256-ZJhJ6eaIG+Jax79bAunqjZjh2/3/xUFnhDGXMZaeSKs=";
  };
  japaneseFontLicense = pkgs.fetchurl {
    url = "${japaneseFontSource}/OFL.txt";
    hash = "sha256-HPw3Ut3Qdrx9RhtmgOQqNF8lefkTGfoEGSt1SzuZP2U=";
  };
  journal = language: pages: pkgs.runCommand "librewolf-journal-${language}" {
    nativeBuildInputs = [ (pkgs.python3.withPackages (p: [ p.brotli p.fonttools ])) ];
  } ''
    mkdir "$out"
    cp ${pages}/{index.html,reference.html} ${source}/{journal.css,journal.js} "$out/"
    cp --reflink=auto ${emblem} "$out/emblem.png"
    cp --reflink=auto ${fonts}/share/fonts/opentype/KHData.otf "$out/KHData.otf"
    cp --reflink=auto ${../../theme/kingdom-hearts/fonts/datascape-jp.woff2} "$out/DatascapeJP.woff2"
    chmod u+w "$out/DatascapeJP.woff2"
    python - ${japaneseFont} "$out" <<'PY'
    import sys
    from pathlib import Path
    from fontTools import subset
    from fontTools.pens.transformPen import TransformPen
    from fontTools.pens.ttGlyphPen import TTGlyphPen
    from fontTools.ttLib import TTFont

    output = Path(sys.argv[2])
    labels = "".join((output / page).read_text(encoding="utf-8") for page in ("index.html", "reference.html"))
    with TTFont(output / "KHData.otf") as khdata:
        needed = {ord(character) for character in labels if character.isprintable()} - khdata.getBestCmap().keys()
    with TTFont(output / "DatascapeJP.woff2", recalcTimestamp=False) as datascape:
        used_stock = needed & datascape.getBestCmap().keys()
        stock_sub = subset.Subsetter(subset.Options(hinting=False, layout_features=[]))
        stock_sub.populate(unicodes=used_stock)
        stock_sub.subset(datascape)
        datascape.flavor = "woff2"
        datascape.save(output / "DatascapeJP.woff2")
    missing = needed - used_stock

    with TTFont(sys.argv[1], recalcTimestamp=False) as font:
        extra = subset.Subsetter(subset.Options(
            hinting=False,
            layout_features=[],
            drop_tables=["GPOS", "GSUB", "GDEF", "DSIG", "BASE", "vhea", "vmtx"],
        ))
        extra.populate(unicodes=missing)
        extra.subset(font)
        assert set(font.getBestCmap() or {}) == missing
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
        for name_id, value in ((1, "Journal JP"), (2, "Regular"), (3, "JournalJP-Regular"), (4, "Journal JP"), (6, "JournalJP-Regular"), (16, "Journal JP"), (17, "Regular")):
            names.setName(value, name_id, 3, 1, 0x0409)
        font.flavor = "woff2"
        font.save(output / "JournalJP.woff2")
    PY
    mkdir -p "$out/share/doc/librewolf-journal"
    cp ${fonts}/share/doc/recollection-stock-typography/attribution.txt "$out/share/doc/librewolf-journal/"
    cp ${../../theme/kingdom-hearts/fonts/OFL-datascape-jp.txt} "$out/share/doc/librewolf-journal/OFL.txt"
    cp ${japaneseFontLicense} "$out/share/doc/librewolf-journal/OFL-LINESeedJP.txt"
    cat > "$out/palette.css" <<'PALETTE'
    :root {
      --canvas: ${khPalette.surface0};
      --ink: ${khPalette.textPrimary};
      --rule: ${khPalette.border};
      --focus: ${khPalette.accentInfo};
      --selection: ${khPalette.border};
      --selection-mid: ${khPalette.surface3};
      --strip: ${khPalette.surface1};
      --gold: ${khPalette.accentGold};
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
  options.workstation.journal = lib.mkOption {
    type = lib.types.attrsOf lib.types.package;
    internal = true;
    readOnly = true;
    description = "The Journal built in each desktop language. workstation-language links the chosen one at the homepage path.";
  };

  config.workstation.journal = {
    en = journal "en" "${source}/en";
    ja = journal "ja" source;
  };

  config.programs.librewolf = {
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
      "browser.startup.homepage" = "file://${config.xdg.stateHome}/workstation/journal/index.html";
      "browser.startup.page" = 1;
      "extensions.activeThemeID" = "firefox-compact-dark@mozilla.org";
      "browser.theme.toolbar-theme" = 0;
      "browser.theme.content-theme" = 0;
      "layout.css.prefers-color-scheme.content-override" = 0;
      "ui.systemUsesDarkTheme" = 1;
    };
  };
}
