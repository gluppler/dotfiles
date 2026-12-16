{ writeShellApplication, coreutils, gawk, gnugrep, gnused, util-linux, rev ? "" }:

writeShellApplication {
  name = "workstation-install";
  runtimeInputs = [ coreutils gawk gnugrep gnused util-linux ];
  runtimeEnv = {
    TEMPLATE = "${../../templates/workstation/flake.nix}";
    WORKSTATION_REV = rev;
  };
  text = builtins.readFile ./install.sh;
}
