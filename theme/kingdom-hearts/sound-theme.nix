{ lib, fetchurl, runCommand, writeText }:

let
  index = ''
    [Sound Theme]
    Name=Kingdom Hearts
    Directories=stereo

    [stereo]
    OutputProfile=stereo
  '';
  sound = name: hash: fetchurl {
    url = "https://raw.githubusercontent.com/Televo/kingdom-hearts-recollection/3a712e83ecbb95e871109a52396d3fda8e7cc67a/Sound%20Effects/User%20Interface/${lib.escapeURL name}.wav";
    inherit hash;
  };
in
runCommand "kh-sound-theme" { passthru = { inherit index; }; } ''
  dir=$out/share/sounds/kingdom-hearts
  mkdir -p "$dir/stereo"
  cp ${writeText "index.theme" index} "$dir/index.theme"
  cp ${sound "Information" "sha256-uf74HYtj6iP/CQSi9SdXjOiIhlvNAfjAZpSRXbGe5CY="} "$dir/stereo/dialog-information.wav"
  cp ${sound "Menu Select" "sha256-yS1WZR29yPPoScUfgxglG5X8cf7Jg4244fRDvjeH64E="} "$dir/stereo/button-pressed.wav"
  cp ${sound "Menu Open" "sha256-5y0M32Q0xXSndPXrje5BAHlPlGzwEsgA1Hc8wJQIFUM="} "$dir/stereo/window-attention.wav"
  cp ${sound "Menu Denied" "sha256-D7Aoyb8RBOcaecou7c5S1tdH0Zaq6mL5kZt8O3TO5OM="} "$dir/stereo/bell-window-system.wav"
  cp ${sound "Menu Move" "sha256-qmp5b9bugebtbgsvmmZZ8BvbhEtMGnBQoui+W1AJZqg="} "$dir/stereo/menu-move.wav"
''
