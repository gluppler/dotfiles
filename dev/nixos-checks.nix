{ desktopUser, mkSystem, nixosConfigurations, lib }:

let
  mkGuest = system: mkSystem {
    inherit system;
    hostModule = ./tests/fixtures/nixos/default.nix;
    compositorModule = ../modules/home/compositor/niri/default.nix;
  };
  profileCheck = _: profile:
    let toplevel = profile.config.system.build.toplevel;
    in
    assert lib.assertMsg profile.config.boot.loader.limine.enableNg
      "Enable boot.loader.limine.enableNg to use the supported Limine installer.";
    builtins.seq toplevel.drvPath toplevel;
in {
  aarch64-linux = lib.mapAttrs profileCheck {
    vm-niri = mkGuest "aarch64-linux";
  };
  x86_64-linux = lib.mapAttrs profileCheck {
    vm-niri-x86_64 = mkGuest "x86_64-linux";
    inherit (nixosConfigurations) nixos niri;
  } // {
    desktop-config-size =
      let
        profile = nixosConfigurations.niri;
        home = profile.config.home-manager.users.${desktopUser};
        target = lib.removePrefix "${home.home.homeDirectory}/" home.xdg.configHome;
        configFiles = lib.escapeShellArg "${home.home-files}/${target}";
      in profile.pkgs.runCommand "desktop-config-size" { } ''
        ${profile.pkgs.bash}/bin/bash ${./desktop-config-size.sh} ${configFiles} > "$out"
      '';
    quickshell-qml = let pkgs = nixosConfigurations.niri.pkgs; in pkgs.runCommand "quickshell-qml" {
      nativeBuildInputs = [ pkgs.qt6.qtdeclarative ];
    } ''
      for source in ${../config/quickshell}/*.qml ${../modules/home/compositor/niri/Adapter.qml}; do
        qmlformat "$source" > /dev/null
      done
      touch "$out"
    '';
  };
}
