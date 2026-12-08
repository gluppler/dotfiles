{ lib, khPalette, ... }:

{
  programs.foot = {
    enable = true;
    settings = {
      main = {
        font = "${khPalette.fontMono}:size=11, ${khPalette.fontMonoFallback}:size=11";
      };
      bell = {
        urgent = "no";
        notify = "no";
      };
      colors = {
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
