{ khPalette, ... }:

{
  programs.git = {
    enable = true;
    settings = {
      init.defaultBranch = "main";
      pull.rebase = true;
      fetch.prune = true;
      diff.colorMoved = "default";
    };
  };

  programs.lazygit = {
    enable = true;
    settings.gui.theme = {
      activeBorderColor = [ khPalette.accentGold "bold" ];
      inactiveBorderColor = [ khPalette.border ];
      selectedLineBgColor = [ khPalette.surface2 ];
      defaultFgColor = [ khPalette.textPrimary ];
    };
  };
}
