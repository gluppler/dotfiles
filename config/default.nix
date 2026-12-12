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
  ];

  fonts.fontconfig.enable = true;

  home.packages = with pkgs; [
    nerd-fonts.symbols-only
    libcanberra-gtk3
    keepassxc
    restic
    file-roller
    ripgrep
    fd
    jq
  ];
}
