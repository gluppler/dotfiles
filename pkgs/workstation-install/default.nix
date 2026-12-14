{ writeShellApplication, coreutils, gawk, gnugrep, gnused, rev ? "" }:

writeShellApplication {
  name = "workstation-install";
  runtimeInputs = [ coreutils gawk gnugrep gnused ];
  runtimeEnv = {
    TEMPLATE = "${../../templates/workstation/flake.nix}";
    WORKSTATION_REV = rev;
  };
  text = builtins.readFile ./install.sh;
}
