{ callPackage, imagemagick, runCommand, xcursorgen }:

let
  cursorName = "Kingdom-Hearts-Glove";
  cursorSize = 24;
  cursorFallback = "Bibata-Modern-Amber";
  cursorArtwork = callPackage ./menu-glove.nix { };
in
runCommand "kingdom-hearts-glove-cursor" {
  nativeBuildInputs = [ imagemagick xcursorgen ];
  passthru = { themeName = cursorName; size = cursorSize; };
} ''
  theme="$out/share/icons/${cursorName}"
  mkdir -p "$theme/cursors" "$out/share/doc/kingdom-hearts-glove-cursor"
  for size in 24 30 36 48; do
    magick "${cursorArtwork}" -resize "$size"x"$size" "PNG32:$size.png"
    printf '%s %s %s %s\n' "$size" "$((size * 96 / 100))" "$((size * 24 / 100))" "$size.png"
  done > cursor.conf
  xcursorgen cursor.conf "$theme/cursors/left_ptr"
  test "$(wc -c < "$theme/cursors/left_ptr")" -le 24576
  for alias in default arrow top_left_arrow pointer pointing_hand hand1 hand2; do
    ln -s left_ptr "$theme/cursors/$alias"
  done
  printf '[Icon Theme]\nName=%s\nInherits=%s\n' "${cursorName}" "${cursorFallback}" > "$theme/index.theme"
  printf '%s\n' 'Menu Glove by Televo, Kingdom Hearts Re:Collection.' \
    'https://github.com/Televo/kingdom-hearts-recollection' > "$out/share/doc/kingdom-hearts-glove-cursor/attribution.txt"
''
