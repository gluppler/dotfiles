{ desktopUser, mkSystem, mkWorkstation, nixosConfigurations, lib }:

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
    consumer-install =
      let
        template = import ../templates/workstation/flake.nix;
        settings = (template.outputs {
          workstation.lib.mkWorkstation = args: args;
        }).nixosConfigurations.workstation;
        host = mkWorkstation (settings // {
          login = "alex";
          systemStateVersion = "24.05";
          homeStateVersion = "25.05";
          hardwareModule = {
            users.users.alex.home = "/srv/home/alex";
            fileSystems."/" = { device = "/dev/disk/by-label/consumer-root"; fsType = "ext4"; };
            fileSystems."/boot" = { device = "/dev/disk/by-label/consumer-esp"; fsType = "vfat"; };
          };
        });
        cfg = host.config;
        home = cfg.home-manager.users.alex;
      in
      assert !(builtins.tryEval settings.login).success;
      assert !(builtins.tryEval settings.systemStateVersion).success;
      assert cfg.fileSystems."/".fsType == "ext4" && cfg.fileSystems."/".device == "/dev/disk/by-label/consumer-root";
      assert cfg.fileSystems."/boot".device == "/dev/disk/by-label/consumer-esp";
      assert !(cfg.fileSystems ? "/home") && !(cfg.fileSystems ? "/nix");
      assert lib.all (swap: swap.device != "/dev/disk/by-label/swap") cfg.swapDevices;
      assert cfg.system.stateVersion == "24.05" && home.home.stateVersion == "25.05";
      assert cfg.users.users.alex.isNormalUser && home.home.homeDirectory == "/srv/home/alex";
      assert cfg.services.lvm.enable && cfg.boot.initrd.services.lvm.enable;
      assert !nixosConfigurations.niri.config.services.lvm.enable;
      assert !(cfg.users.users ? gluppler) && builtins.attrNames cfg.home-manager.users == [ "alex" ];
      assert cfg.users.mutableUsers && cfg.services.displayManager.sddm.enable;
      assert cfg.systemd.services ? "home-manager-alex";
      assert home.xdg.configFile ? "niri/config.kdl";
      builtins.seq cfg.system.build.toplevel.drvPath (host.pkgs.writeText "consumer-install" "ok");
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
