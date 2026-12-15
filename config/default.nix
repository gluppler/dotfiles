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
  };

  home.packages = with pkgs; [
    nerd-fonts.symbols-only
    libcanberra-gtk3
    keepassxc
    restic
    (callPackage ../pkgs/file-roller.nix { })
    ripgrep
    fd
    jq
  ];
}
