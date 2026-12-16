{ writeShellApplication, coreutils, diffutils, gnugrep, jq, quickshell, systemd }:

writeShellApplication {
  name = "workstation-refresh-quickshell";
  runtimeInputs = [ coreutils diffutils gnugrep jq quickshell systemd ];
  text = builtins.readFile ./refresh.sh;
}
