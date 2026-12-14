{ config, lib, pkgs, osConfig, ... }:

let
  command = pkgs.writeShellApplication {
    name = "workstation-language";
    runtimeInputs = [ pkgs.coreutils ];
    text = lib.replaceStrings [ "@default@" "@journal_en@" "@journal_ja@" ]
      [ osConfig.workstation.language "${config.workstation.journal.en}" "${config.workstation.journal.ja}" ]
      (builtins.readFile ./workstation-language.sh);
  };
in
{
  home.packages = [ command ];
  home.activation.workstationLanguage = lib.hm.dag.entryAfter [ "writeBoundary" ] ''
    run ${lib.getExe command} refresh > /dev/null
  '';
}
