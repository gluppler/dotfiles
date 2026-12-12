set -eu
wall=$1
heart=$2
dest=$3
mask=$4
canvas=$5
wash=$6
magick "$heart" -trim +repage -resize 448x448 +dither -colors 192 -strip PNG8:"$dest/title-heart.png"
magick -respect-parentheses -size 920x1000 "xc:$canvas" +size \
  \( "$wall" -crop 2000x850+280+460 +repage -resize '920x250!' -colorspace gray \
    -contrast-stretch 5%x2% -negate -colorspace sRGB +level-colors "$wash,$canvas" \
    \( -size 512x512 radial-gradient:white-black -level 16%,78% -resize '920x250!' \) \
    -geometry +0+0 -compose CopyOpacity -composite \) -geometry +0+730 -compose Over -composite \
  \( "$wall" -crop 1240x1600+2320+600 +repage -resize 930x1200 -modulate 109,112 \
    \( -background none -density 144 "$mask" -alpha extract -resize 930x1200 \) \
    -geometry +0+0 -compose CopyOpacity -composite -trim +repage -resize x925 \) \
  -geometry +146+23 -compose Over -composite -strip -sampling-factor 4:2:0 -quality 81 "$dest/title-plate.jpg"
test "$(wc -c < "$dest/title-plate.jpg")" -le 65536
test "$(wc -c < "$dest/title-heart.png")" -le 65536
