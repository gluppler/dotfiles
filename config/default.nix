{ pkgs, ... }:

{
  imports = [
    ./zsh
    ./foot
    ./tmux
    ./yazi
    ./neovim
    ./git
    ./fastfetch
    ./ssh
    ./media
    ./btop
    ./librewolf
    ./language
  ];

  fonts.fontconfig.enable = true;

  xdg.userDirs = {
    enable = true;
    createDirectories = true;
    setSessionVariables = true;
  };

  home.packages = with pkgs; [
    nerd-fonts.symbols-only
    libcanberra-gtk3
    keepassxc
    restic
    (callPackage ../pkgs/file-roller.nix { })
    (callPackage ../pkgs/kh-packages { })
    ripgrep
    fd
    jq
  ];
}
