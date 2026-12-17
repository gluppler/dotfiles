set -eu
dest=$1
canvas=$2
duo=$3
ensemble=$4
duo_mask=$5
ensemble_mask=$6
reveal=$7
style=$8
pencil=$9
shift 9

plate() {
  source=$1
  guide=$2
  outline=$3
  feather=$4
  crop=$5
  magick -respect-parentheses "$source" -resize "$guide" \
    \( +clone -fill black -colorize 100 -fill white \
       -draw "polygon $outline" -blur "0x$feather" \) \
    -alpha off -compose CopyOpacity -composite -crop "$crop" +repage \
    -background "$canvas" -alpha remove -alpha off \
    -resize '768x896>' +dither -colors 256 -strip PNG8:"$dest/plate-$6.png"
}

illustration() {
  source=$1
  crop=$2
  geometry=$3
  mask=$4
  index=$5
  magick -respect-parentheses "$source" -crop "$crop" +repage -resize "$geometry" -write mpr:paint \
    -colorspace Gray -contrast-stretch 0.5%x1% -colorspace sRGB +level-colors "$canvas,#b8cfdf" \
    \( +clone -colorspace Gray -fx 'sin(pi*i/(w-1))^0.5*sin(pi*j/(h-1))^0.5' \) \
    -alpha off -compose CopyOpacity -composite -background "$canvas" -alpha remove -alpha off \
    \( mpr:paint \( -background none -density 144 "$mask" -alpha extract -resize "$geometry!" \) \
       -compose CopyOpacity -composite \) -compose Over -composite \
    +dither -strip "$format:$dest/plate-$index.png"
}
if [ "$style" = opening ]; then
  format=PNG24
  illustration "$duo" 1240x1600+2320+600 1240x1600 "$duo_mask" 0
  illustration "$ensemble" 1625x2060+1588+273 1625x2060 "$ensemble_mask" 1
else
  format=PNG8
  illustration "$duo" 1240x1600+2320+600 651x840 "$duo_mask" 0
  illustration "$ensemble" 1625x2060+1588+273 650x824 "$ensemble_mask" 1
fi

world() {
  magick "$1" -resize '500x500>' -background "$canvas" -alpha remove -alpha off \
    -define png:compression-level=9 -strip PNG24:"$dest/plate-$2.png"
}
if [ "$style" = gallery ]; then
  cp "$1" "$dest/emblem.png"
  magick "$2" -resize 96x96 -strip PNG32:"$dest/wayfinder.png"
  magick -size 1x256 gradient:'#cee1eb-#8598ae' -rotate 270 -strip PNG24:"$dest/rail.png"
  magick -size 1x256 gradient:'#77ffe1-#202bdd' -rotate 270 -strip PNG24:"$dest/fill.png"
  test "$(wc -c < "$dest/wayfinder.png")" -le 24576
  for strip in rail fill; do
    test "$(wc -c < "$dest/$strip.png")" -le 1024
  done
  world "$3" 2
  world "$4" 3
  shift 4
fi

if [ "$#" -eq 2 ]; then
  plate "$1" 1438x1080 \
    '819,858 827,799 1013,584 1045,463 1053,391 1050,334 1080,274 1090,147 1077,97 1095,2 1354,2 1385,193 1333,321 1367,555 1381,677 1422,804 1429,855' \
    8 650x866+788+0 4
  plate "$2" 568x425 \
    '317,301 333,279 380,252 406,230 423,198 421,172 418,141 416,115 413,73 399,62 351,61 326,53 370,38 422,13 468,0 548,0 567,13 567,309 539,310 419,310' \
    3 267x311+301+0 5
fi
if [ "$style" = opening ] && [ "$reveal" = 1 ]; then
  for full in "$dest"/plate-*.png; do
    magick -respect-parentheses "$full" -colorspace Gray -blur 0x0.65 \
      \( +clone -negate -blur 0x3.6 \) -compose ColorDodge -composite \
      -level 8%,98% -colorspace sRGB +level-colors "$pencil,$canvas" \
      +dither -colors 24 -strip PNG8:"$dest/pencil-${full##*plate-}"
    test "$(wc -c < "$dest/pencil-${full##*plate-}")" -le 262144
  done
elif [ "$reveal" = 1 ]; then
  for full in "$dest"/plate-*.png; do
    index=${full##*plate-}
    case "$index" in
      0.png) crop=440x380+145+35 ;;
      1.png) crop=404x355+190+145 ;;
      2.png) crop=352x358+75+74 ;;
      3.png) crop=347x340+95+48 ;;
      4.png) crop=470x415+132+12 ;;
      5.png) crop=201x187+65+6 ;;
    esac
    magick -respect-parentheses "$full" -crop "$crop" +repage -resize '640x510>' \
      -colorspace Gray \( +clone -negate -blur 0x4 \) -compose ColorDodge -composite \
      -level 25%,99% -colorspace sRGB +level-colors "#b9ada2,$canvas" \
      \( +clone -colorspace Gray -fx 'min(1,i/(0.1*w))*min(1,j/(0.11*h))*min(1,(h-1-j)/(0.16*h))' \) \
      -alpha off -compose CopyOpacity -composite -background "$canvas" -alpha remove -alpha off \
      +dither -colors 48 -strip PNG8:"$dest/detail-$index"
    test "$(wc -c < "$dest/detail-$index")" -le 65536
  done
fi
if [ "$style" = gallery ]; then
  for file in "$dest"/plate-*.png; do
    test "$(wc -c < "$file")" -le 262144
  done
fi
