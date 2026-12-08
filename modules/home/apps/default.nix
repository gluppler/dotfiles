{ pkgs, ... }:

{
  imports = [
    ./zsh.nix
    ./foot.nix
    ./tmux.nix
    ./yazi.nix
    ./neovim.nix
    ./git.nix
    ./fastfetch.nix
    ./ssh.nix
    ./media.nix
    ./btop.nix
    ./librewolf.nix
  ];

  fonts.fontconfig.enable = true;

  home.packages = with pkgs; [
    nerd-fonts.symbols-only
    inter
    libcanberra-gtk3
    keepassxc
    restic
    file-roller
    ripgrep
    fd
    jq
  ];
}
