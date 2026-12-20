{ lib, pkgs, khPalette, ... }:

let
  openMonoNerd = pkgs.stdenvNoCC.mkDerivation rec {
    pname = "openmono-nerd";
    version = "1.001";
    src = pkgs.fetchurl {
      url = "https://github.com/anomalyco/openmono/releases/download/v${version}/OpenMonoNerd-${version}.zip";
      hash = "sha256-HOQfwJ7BgCROzBwV0B2it1X+SRKMR5ZLiiPnYx3A5mc=";
    };
    meta = {
      homepage = "https://github.com/anomalyco/openmono";
      license = lib.licenses.ofl;
    };
    nativeBuildInputs = [ pkgs.unzip ];
    installPhase = ''
      runHook preInstall
      install -Dm644 -t "$out/share/fonts/truetype" ttf/*.ttf
      install -Dm644 -t "$out/share/doc/${pname}" OFL.txt NERD-FONTS.md
      cp -r licenses "$out/share/doc/${pname}/"
      fontBytes=$(set -o pipefail; du -sb "$out" | cut -f1)
      test "$fontBytes" -le "$((13 * 1024 * 1024))"
      runHook postInstall
    '';
  };
in
{
  fonts.fontconfig.defaultFonts.monospace = [ khPalette.fontMono "Inconsolata" "Noto Sans Mono CJK JP" ];
  home.packages = [ openMonoNerd pkgs.inconsolata ];

  programs.foot = {
    enable = true;
    settings = {
      main = {
        font = "monospace:size=11, ${khPalette.fontMonoFallback}:size=11";
      };
      bell = {
        system = "no";
        visual = "yes";
        urgent = "no";
        notify = "no";
      };
      colors-dark = {
        alpha = 0.72;
        background = lib.removePrefix "#" khPalette.surface0;
        foreground = lib.removePrefix "#" khPalette.textPrimary;
        regular0 = lib.removePrefix "#" khPalette.ansiBlack;
        regular1 = lib.removePrefix "#" khPalette.stateDanger;
        regular2 = lib.removePrefix "#" khPalette.gaugeHpEmerald;
        regular3 = lib.removePrefix "#" khPalette.accentGold;
        regular4 = lib.removePrefix "#" khPalette.gaugeMpCobalt;
        regular5 = lib.removePrefix "#" khPalette.accentMutedGold;
        regular6 = lib.removePrefix "#" khPalette.accentInfo;
        regular7 = lib.removePrefix "#" khPalette.textPrimary;
        bright0 = lib.removePrefix "#" khPalette.ansiBrightBlack;
        bright3 = lib.removePrefix "#" khPalette.textHighlight;
        bright6 = lib.removePrefix "#" khPalette.gaugeDriveCyan;
      };
    };
  };
}
