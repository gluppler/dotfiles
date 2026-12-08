{ fetchurl, imagemagick, runCommand }:

let
  cursorArtwork = fetchurl {
    url = "https://raw.githubusercontent.com/Televo/kingdom-hearts-recollection/3a712e83ecbb95e871109a52396d3fda8e7cc67a/Detailed/Config/Menu%20Glove.png";
    hash = "sha256-LcPY196Meu0RbddjnpGcFHooA6Dm4jOsYVNEG2Lp7Hk=";
  };
in
runCommand "kh-menu-glove.png" { nativeBuildInputs = [ imagemagick ]; } ''
  magick "${cursorArtwork}" -trim +repage -resize 128x128 -strip PNG32:"$out"
  test "$(wc -c < "$out")" -le 32768
''
