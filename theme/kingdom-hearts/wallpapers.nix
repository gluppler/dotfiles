{ fetchurl, imagemagick, lib, runCommand }:

let
  source = "https://raw.githubusercontent.com/Televo/kingdom-hearts-recollection/3a712e83ecbb95e871109a52396d3fda8e7cc67a/Wallpapers";
  boxart = import ./workspace-wallpaper.nix { inherit fetchurl; boxart = true; };
  designs = [
    {
      name = "Classic";
      style = "sha256-I8XaS+edeN+mr2D13mRnZNost6Xk4khJH9nRICI3seQ=";
      rando = "sha256-boMJqji9SBFfEM7N9MHpAcvH7wNfqPU7R3iMcl5BeA0=";
    }
    {
      name = "ReMix";
      style = "sha256-neEKSuVk9t7jeWdpm/HE1itH5rPiwSlxt61McsZicr4=";
      rando = "sha256-a5vu8yvurHOVPfunOFdtiBlnLdYI2hViF9kXKHc7fXU=";
    }
    {
      name = "Dream Drop";
      style = "sha256-ZtDhcaBaJaxOseX/gVvnJrlBhW3oDIh1aE+fSCOUBC0=";
      rando = "sha256-FTT1gvncQTKBV8e3u18DbSfzdQuJ92fRsF7DqGTenGk=";
    }
    {
      name = "Sleep";
      style = "sha256-RmXgKa0tCbRLMfG6WDrek1lvVw+FaKKVknSfHDhhDWA=";
      rando = "sha256-tSLYA/hhqppDDMeuTR3eg4Ylc/4mkaKvHWigtXP8yek=";
    }
    {
      name = "Tres";
      style = "sha256-ZHkaW+9nxTehvoHcNiZKp3/4WL5ggmRJP1Np11ZRElk=";
      rando = "sha256-mGaDy6cX2Q/GHXMkarJd5pfazG6p+jLYhUoYY+awc3s=";
    }
    {
      name = "Anniversary";
      style = "sha256-48FcZRQ3fAPDuQDFfbiiwM4hbqrMxJUyS0sHeRJhFSQ=";
      rando = "sha256-KW7Tb6rKrSd3FfVwJJk0MwzmXr2JjZ6TrAL35azyHyo=";
    }
    {
      name = "Elaborate";
      style = "sha256-eZFpOXrK1x1OlD41QMtNw46n6+NEp8/yJZBY1l+NRF4=";
      rando = "sha256-2MorQlVCWJmXwrK3JuaUk/+4fI8IcR3/vh/hpr04BXU=";
    }
    {
      name = "Melody";
      style = "sha256-hMPJM9/1l/1sreF/WcvUjcMGtZhlHRzXm2K12gDshMc=";
      rando = "sha256-Hx92Gu9nCwItFuWFOSKEW71z2cZm61Sm2gFT//thmKs=";
    }
  ];
  keyOf = name: lib.toLower (lib.replaceStrings [ " " ] [ "-" ] name);
  buildWallpaper = design: variant:
    let
      name = "${design.name} ${variant}";
      original = fetchurl {
        url = "${source}/${lib.escapeURL name}%20Wallpaper.jpg";
        hash = design.${lib.toLower variant};
      };
      filename = "${keyOf name}.jpg";
    in
    "install_wallpaper ${lib.escapeShellArgs [ original filename ]}";
in
runCommand "kh-stock-wallpapers" {
  nativeBuildInputs = [ imagemagick ];
  passthru.designs = map (design: { inherit (design) name; key = keyOf design.name; }) designs;
} ''
  mkdir -p "$out"
  ln -s "${boxart}" "$out/boxart.jpg"
  total_bytes=$(stat -Lc %s "$out/boxart.jpg")

  install_wallpaper() {
    local output="$out/$2" bytes quality=76
    case "$2" in
      classic-style.jpg) quality=87 ;;
      elaborate-*.jpg) quality=72 ;;
      melody-style.jpg) quality=80 ;;
      tres-style.jpg) quality=78 ;;
    esac
    magick -limit thread 1 "$1" -strip -sampling-factor 4:4:4 -quality "$quality" "$output"
    test "$(magick identify -ping -format '%m %wx%h' "$output")" = 'JPEG 4000x2400'
    bytes=$(stat -c %s "$output")
    test "$bytes" -le 2097152
    total_bytes=$((total_bytes + bytes))
  }

  ${lib.concatMapStringsSep "\n" (design:
    lib.concatMapStringsSep "\n" (buildWallpaper design) [ "Style" "Rando" ]
  ) designs}
  test "$total_bytes" -le 23068672
''
