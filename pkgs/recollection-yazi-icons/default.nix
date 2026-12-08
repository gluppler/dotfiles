{ fetchurl, lib, python3, runCommand }:

let
  manifest = ../../config/yazi/recollection-icons.json;
  icons = builtins.fromJSON (builtins.readFile manifest);
  buildPython = python3.withPackages (p: [ p.fonttools p.pillow ]);
in
runCommand "recollection-yazi-icons" { nativeBuildInputs = [ buildPython ]; } ''
  mkdir -p icons "$out/share/fonts/truetype" "$out/share/doc/recollection-yazi-icons"
  ${lib.concatStringsSep "\n" (lib.mapAttrsToList (role: icon:
    "ln -s ${fetchurl { inherit (icon) url hash; }} icons/${role}.png"
  ) icons)}
  font="$out/share/fonts/truetype/ReCollectionFileIcons.ttf"
  python ${./build-font.py} ${manifest} icons "$font"
  test "$(wc -c < "$font")" -le 32768
  printf '%s\n' 'Icon artwork by Televo, Kingdom Hearts Re:Collection.' \
    'https://github.com/Televo/kingdom-hearts-recollection' \
    > "$out/share/doc/recollection-yazi-icons/attribution.txt"
''
