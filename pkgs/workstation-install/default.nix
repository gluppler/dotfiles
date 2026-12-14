{ writeShellApplication, coreutils, gawk, gnugrep, gnused, efibootmgr, rev ? "" }:

writeShellApplication {
  name = "workstation-install";
  runtimeInputs = [ coreutils gawk gnugrep gnused efibootmgr ];
  runtimeEnv = {
    TEMPLATE = "${../../templates/workstation/flake.nix}";
    WORKSTATION_REV = rev;
  };
  text = builtins.readFile ./install.sh;
}
