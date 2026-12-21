{ config, lib, pkgs, khPalette, ... }:

let
  unlockPolicy = "share/polkit-1/actions/org.keepassxc.KeePassXC.policy";
  fcitxService = "share/dbus-1/services/org.fcitx.Fcitx5.service";
  dbus = config.services.dbus;
  useBroker = dbus.enable && dbus.implementation == "broker";
  brokerUnit = config.systemd.user.services.dbus-broker or { };
  brokerReadsProfiles = useBroker
    && !(brokerUnit ? environment.XDG_DATA_DIRS) && !(brokerUnit ? environment.XDG_DATA_HOME)
    && !(lib.any (key: builtins.hasAttr key (brokerUnit.serviceConfig or { }))
      [ "Environment" "EnvironmentFile" "UnsetEnvironment" "PassEnvironment" ])
    && lib.elem "/share" (config.environment.profileRelativeSessionVariables.XDG_DATA_DIRS or [ ]);
  hmUsers = builtins.attrValues (config.home-manager.users or { });
  fcitxUsers = builtins.filter
    (user: (user.i18n.inputMethod.enable or false) && (user.i18n.inputMethod.type or null) == "fcitx5")
    hmUsers;
  fcitxPackages = lib.unique (map (user: user.i18n.inputMethod.package) fcitxUsers);
  sharedFcitxPackage = brokerReadsProfiles
    && (config.home-manager.useUserPackages or false)
    && lib.elem "/run/current-system/sw" (config.environment.profiles or [ ])
    && hmUsers != [ ]
    && builtins.length fcitxUsers == builtins.length hmUsers
    && builtins.length fcitxPackages == 1;
  systemPath = toString config.system.path;
  packages = lib.unique (map toString dbus.packages);
  systemProfile = brokerReadsProfiles
    && lib.elem "/run/current-system/sw" (config.environment.profiles or [ ])
    && lib.elem systemPath packages;
  systemFcitxService = systemProfile && sharedFcitxPackage;
  servicePackages = lib.optionals systemProfile (lib.remove systemPath packages);
  brokerLaunch = pkgs.writeShellScript "workstation-user-bus" (
    lib.optionalString systemProfile ''
      if [[ ''${XDG_DATA_DIRS:-} == *:/run/current-system/sw/share ]]; then
        XDG_DATA_DIRS=''${XDG_DATA_DIRS%:/run/current-system/sw/share}
      fi
    '' + ''
      exec "$@"
    ''
  );
  brokerSession = pkgs.runCommand "dbus-broker-session.conf" { } ''
    shopt -s nullglob
    substitute ${config.environment.etc."dbus-1".source}/session.conf "$out" \
      --replace-fail '<allow send_destination="*" eavesdrop="true"/>' '<allow send_destination="*"/>' \
      --replace-fail '<allow eavesdrop="true"/>' '<allow receive_sender="*"/>'
    for package in ${lib.escapeShellArgs servicePackages}; do
      directory="$package/share/dbus-1/services"
      files=("$directory"/*.service)
      (( ''${#files[@]} )) || continue
      for file in "''${files[@]}"; do
        target="${config.system.path}/share/dbus-1/services/''${file##*/}"
        [[ -f "$file" && -f "$target" && "$(realpath "$file")" == "$(realpath "$target")" ]] || continue 2
      done
      substituteInPlace "$out" --replace-fail "<servicedir>$directory</servicedir>" ""
    done
  '';
in
{
  imports = [
    ./memory.nix
    ./ultra-low-ram.nix
    ./vpn.nix
    ./kh-boot.nix
    ./removable-boot.nix
    ./development.nix
    ./language.nix
    ./generations.nix
    {
      options.workstation.intelMedia.enable = lib.mkEnableOption "the Intel VA-API media driver" // {
        default = config.hardware.cpu.intel.updateMicrocode;
        defaultText = lib.literalExpression "config.hardware.cpu.intel.updateMicrocode";
      };
      options.workstation.systemFcitxService = lib.mkOption {
        type = lib.types.bool;
        internal = true;
        readOnly = true;
        default = systemFcitxService;
      };
    }
  ];

  nix.settings.experimental-features = [ "nix-command" "flakes" ];

  boot.loader.limine.enable = lib.mkDefault true;
  boot.loader.limine.enableNg = lib.mkDefault true;
  boot.loader.grub.enable = lib.mkDefault false;

  networking.networkmanager.enable = lib.mkDefault false;
  networking.wireless.iwd.enable = lib.mkDefault true;
  networking.useNetworkd = lib.mkDefault (!config.networking.networkmanager.enable);
  systemd.network.enable = lib.mkDefault (!config.networking.networkmanager.enable);
  services.resolved.enable = lib.mkDefault true;
  hardware.bluetooth.enable = lib.mkDefault true;
  hardware.enableRedistributableFirmware = lib.mkDefault true;
  services.fwupd.enable = lib.mkDefault true;
  services.logind.settings.Login = {
    HandleLidSwitch = lib.mkDefault "suspend";
    HandleLidSwitchDocked = lib.mkDefault "ignore";
    HandlePowerKey = lib.mkDefault "suspend";
  };

  services.seatd.enable = true;
  programs.dconf.enable = lib.mkDefault true;
  environment.etc."dbus-broker/launch" = lib.mkIf useBroker {
    source = brokerLaunch;
  };
  environment.etc."dbus-broker/session.conf" = lib.mkIf useBroker {
    source = brokerSession;
  };
  systemd.user.services.dbus-broker = lib.mkIf useBroker {
    restartTriggers = [ brokerSession ];
    serviceConfig.ExecStart = [
      ""
      "${brokerLaunch} ${dbus.brokerPackage}/bin/dbus-broker-launch --scope user --config-file=/etc/dbus-broker/session.conf"
    ];
  };
  security.polkit.enable = true;
  services.fprintd = {
    enable = lib.mkDefault true;
    enablePam = lib.mkDefault false;
  };
  security.pam.services.swaylock = {
    fprintAuth = lib.mkDefault config.services.fprintd.enable;
    rules.auth.fprintd = {
      order = config.security.pam.services.swaylock.rules.auth.unix.order + 10;
      settings = { max-tries = 1; timeout = 5; };
    };
  };
  security.rtkit.enable = true;
  hardware.graphics.enable = lib.mkDefault true;
  hardware.graphics.extraPackages = lib.mkIf config.workstation.intelMedia.enable [ pkgs.intel-media-driver ];

  fonts.packages = [ (pkgs.callPackage ../../pkgs/recollection-stock-typography { }) ];
  fonts.fontconfig.aliases = lib.genAttrs (with khPalette; [ fontMenu fontGummi fontData fontTitle ])
    (_: { accept = [ "Datascape JP" "Noto Sans CJK JP" ]; });

  services.displayManager.sessionPackages = [ pkgs.niri ];
  systemd.packages = [ pkgs.niri ];
  systemd.user.services.niri = {
    enableDefaultPath = false;
    restartIfChanged = false;
  };

  services.pipewire = {
    enable = true;
    alsa.enable = true;
    pulse.enable = true;
    wireplumber.enable = true;
    extraConfig.pipewire."99-no-x11-bell"."context.properties"."module.x11.bell" = false;
  };

  services.upower.enable = true;
  services.udev.packages = [ pkgs.brightnessctl ];

  xdg.portal = {
    enable = true;
    config.common.default = lib.mkDefault [ "gtk" ];
    config.common."org.freedesktop.impl.portal.ScreenCast" = lib.mkDefault [ "wlr" ];
    config.common."org.freedesktop.impl.portal.Screenshot" = lib.mkDefault [ "wlr" ];
    extraPortals = [
      (pkgs.xdg-desktop-portal-wlr.overrideAttrs (old: lib.optionalAttrs (old.version == "0.9.0") {
        postPatch = (old.postPatch or "") + ''
          substituteInPlace src/screencast/screencast_common.c \
            --replace-fail 'if (!(device->available_nodes' 'if (!device || !(device->available_nodes'
          substituteInPlace src/screencast/pipewire_screencast.c \
            --replace-fail 'if (!cast->avoid_dmabufs) {' 'if (!cast->avoid_dmabufs && cast->ctx->gbm) {'
          substituteInPlace src/screencast/wlr_screencopy.c \
            --replace-fail $'\tcast->wlr_session.wlr_frame = frame;\n' "" \
            --replace-fail $'\tzwlr_screencopy_frame_v1_add_listener(frame, &wlr_frame_listener, cast);' \
              $'\tcast->wlr_session.wlr_frame = frame;\n\tzwlr_screencopy_frame_v1_add_listener(frame, &wlr_frame_listener, cast);'
        '';
      }))
      pkgs.xdg-desktop-portal-gtk
    ];
  };

  programs.zsh.enable = true;
  users.defaultUserShell = pkgs.zsh;

  environment.systemPackages = (with pkgs; [
    niri
    foot
    tmux
    yazi
    neovim
    (linkFarm "keepassxc-polkit" { "${unlockPolicy}" = "${keepassxc}/${unlockPolicy}"; })
    git
    python3
    pciutils
    usbutils
    efibootmgr
  ]) ++ lib.optional sharedFcitxPackage (pkgs.linkFarm "fcitx5-dbus-service" {
    "${fcitxService}" = "${builtins.head fcitxPackages}/${fcitxService}";
  });
}
