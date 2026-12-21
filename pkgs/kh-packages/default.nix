{ writeShellApplication, coreutils, diffutils, fzf, jq, libnotify, nix, util-linux }:

let
  update = writeShellApplication {
    name = "kh-workstation-update";
    runtimeInputs = [ coreutils diffutils nix util-linux ];
    text = builtins.readFile ./update.sh;
  };
in writeShellApplication {
  name = "kh-packages";
  runtimeInputs = [ coreutils fzf jq libnotify nix util-linux ];
  runtimeEnv.UPDATE = "${update}/bin/kh-workstation-update";
  text = builtins.readFile ./packages.sh;
  passthru = { inherit update; };
}
