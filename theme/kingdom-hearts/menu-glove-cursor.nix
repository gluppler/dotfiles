{ imagemagick, runCommand, xcursorgen }:

let
  cursorName = "Kingdom-Hearts-Glove";
  cursorSize = 32;
  cursorRasters = [ cursorSize 40 48 64 ];
  cursorFallback = "Bibata-Modern-Amber";
in
runCommand "kingdom-hearts-glove-cursor" {
  nativeBuildInputs = [ imagemagick xcursorgen ];
  passthru = { themeName = cursorName; size = cursorSize; };
} ''
  theme="$out/share/icons/${cursorName}"
  mkdir -p "$theme/cursors"
  build_cursor() {
    local role="$1" art="$2" angle="$3" tip_x="$4" tip_y="$5" scale="''${6:-100}"
    local size fit raster width height x y
    magick -background none -density 144 "$art" -strip -rotate "$angle" -trim +repage "PNG32:$role.png"
    for size in ${toString cursorRasters}; do
      raster="$role-$size.png"
      fit=$((size * scale / 100))
      read -r width height < <(magick "$role.png" -resize "$fit"x"$fit" \
        -write "PNG32:$raster" -format '%w %h\n' info:)
      x=$((width * tip_x / 100))
      y=$((height * tip_y / 100))
      test "$(magick "$raster" -format "%[fx:u.p{$x,$y}.a >= 0.5]" info:)" = 1
      printf '%s %s %s %s\n' "$size" "$x" "$y" "$raster"
    done > "$role.conf"
    xcursorgen "$role.conf" "$theme/cursors/$role"
    test "$(wc -c < "$theme/cursors/$role")" -le 32768
  }

  build_cursor left_ptr ${./pointer-glove.svg} -36 6 10
  build_cursor hand2 ${./pointer-glove.svg} 5 33 5
  build_cursor grab ${./grab-glove-open.svg} 0 50 55 87
  build_cursor grabbing ${./grab-glove-closed.svg} 0 50 50 87
  for alias in default arrow top_left_arrow; do
    ln -s left_ptr "$theme/cursors/$alias"
  done
  for alias in pointer pointing_hand hand1; do
    ln -s hand2 "$theme/cursors/$alias"
  done
  for alias in openhand; do
    ln -s grab "$theme/cursors/$alias"
  done
  for alias in closedhand dnd-move; do
    ln -s grabbing "$theme/cursors/$alias"
  done
  printf '[Icon Theme]\nName=%s\nInherits=%s\n' "${cursorName}" "${cursorFallback}" > "$theme/index.theme"
''
