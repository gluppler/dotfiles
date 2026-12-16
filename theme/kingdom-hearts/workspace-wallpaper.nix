{ fetchurl, boxart ? false }:
if !boxart then fetchurl {
  url = "https://raw.githubusercontent.com/Televo/kingdom-hearts-recollection/3a712e83ecbb95e871109a52396d3fda8e7cc67a/Wallpapers/KH2FM%20Title%20Wallpaper.jpg";
  hash = "sha256-1evjog/1sdGzD9T3/Zc0B4ADeOcCF23+hvCf2GcK0Fs=";
} else fetchurl {
  url = "https://raw.githubusercontent.com/Televo/kingdom-hearts-recollection/3a712e83ecbb95e871109a52396d3fda8e7cc67a/Wallpapers/KH2FM%20Boxart%20Wallpaper.jpg";
  hash = "sha256-90ceXesy1/mEOJft6CQ8/iiHNtusR5h7dO/1v2oaKkA=";
}
