{ fetchurl, lib, python3, runCommand }:

let
  fonts = {
    "KHMenu.otf" = "sha256-lQ99eeRYdgqWI9t4sf/PavAqFhweuKCWLmdLFxNwRxg=";
    "KHMenuBold.otf" = "sha256-F0L8bQ0FIKD+kGJxfzT7AUUnicFZoPjpvbqw8Kgea7U=";
    "KHMenuItalic.otf" = "sha256-JFPxocOoUoGNdrjl0wE7joz0f8D7aNs5LOcKTL4oudE=";
    "KHMenuBoldItalic.otf" = "sha256-fO8SzyZQbQ/RNGdrWCSTA+DXBTGi2doFRfVGMTckGDI=";
    "KHGummi.otf" = "sha256-PfNeVglS5Yq3WOH9o/GO+cX37cRZJa166SB8og8IoLQ=";
    "KHData.otf" = "sha256-ITzK73Yt70z5wEHc/BMjv+GN9S37M+44E8V5wCGu8Ug=";
    "KHTitle.otf" = "sha256-1Zg1/Oibk9RdJF42Gzu/2W9wM8dMubPTsVJ5CRW11Ew=";
  };
  stockPython = python3.withPackages (p: [ p.brotli p.fonttools ]);
  source = "https://raw.githubusercontent.com/Televo/kingdom-hearts-recollection/3a712e83ecbb95e871109a52396d3fda8e7cc67a/Fonts";
in
runCommand "recollection-stock-typography" { nativeBuildInputs = [ stockPython ]; } ''
  mkdir -p "$out/share/fonts/opentype" "$out/share/fonts/truetype" "$out/share/doc/recollection-stock-typography"
  ${lib.concatStringsSep "\n" (lib.mapAttrsToList (file: hash:
    "ln -s ${fetchurl { url = "${source}/${file}"; inherit hash; }} $out/share/fonts/opentype/${file}"
  ) fonts)}
  python - ${../../theme/kingdom-hearts/fonts/datascape-jp.woff2} "$out/share/fonts/truetype/DatascapeJP.ttf" <<'FONT'
  import sys
  from fontTools.ttLib import TTFont
  with TTFont(sys.argv[1], recalcTimestamp=False) as font:
      for char in " \u00a0\u3000ひらがなカタカナ漢字無線未接続":
          if ord(char) not in font.getBestCmap():
              raise ValueError(f"Datascape JP lacks U+{ord(char):04X}. Run extend.py.")
      font.flavor = None
      font.save(sys.argv[2])
  FONT
  fontBytes=$(set -o pipefail; du -sbL "$out/share/fonts" | cut -f1)
  test "$fontBytes" -le 524288
  cp ${../../theme/kingdom-hearts/fonts/OFL-datascape-jp.txt} "$out/share/doc/recollection-stock-typography/"
  printf '%s\n' 'Re:Collection display fonts by Televo.'     'https://github.com/Televo/kingdom-hearts-recollection'     > "$out/share/doc/recollection-stock-typography/attribution.txt"
''
