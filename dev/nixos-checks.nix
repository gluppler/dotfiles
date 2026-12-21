{ self, desktopUser, mkWorkstation, nixosConfigurations, lib }:

let
  configFiles =
    let
      home = nixosConfigurations.niri.config.home-manager.users.${desktopUser};
      target = lib.removePrefix "${home.home.homeDirectory}/" home.xdg.configHome;
    in lib.escapeShellArg "${home.home-files}/${target}";
  prepareDesktopFonts = ''
    fonts=${nixosConfigurations.niri.config.environment.etc.fonts.source}
    substitute "$fonts/fonts.conf" "$TMPDIR/desktop-fonts.conf" --replace-fail /etc/fonts/conf.d "$fonts/conf.d"
  '';
  packageNamed = name: packages:
    lib.findSingle (package: (package.name or "") == name)
      (throw "Missing deployed package ${name}")
      (throw "Multiple deployed packages named ${name}")
      packages;
  profileCheck = _: profile:
    let
      toplevel = profile.config.system.build.toplevel;
      home = profile.config.home-manager.users.${desktopUser};
      shell = packageNamed profile.pkgs.quickshell.name home.home.packages;
      files = home.xdg.configFile;
      shotlock = files."quickshell/Shotlock.qml" or null;
      gtk4 = files."gtk-4.0/settings.ini".text;
      sound = home.dconf.settings."org/gnome/desktop/sound" or { };
      directory = lib.findFirst (rule: (rule.url or null) == "*/" && !(rule ? is))
        { } (home.programs.yazi.theme.filetype.rules or [ ]);
      palette = import ../theme/kingdom-hearts/palette.nix;
      fetch = home.programs.fastfetch.settings;
    in
    assert profile.pkgs.stdenv.hostPlatform.system == "x86_64-linux";
    assert lib.assertMsg (builtins.elem ../pkgs/quickshell-virtual-source.patch (shell.patches or [ ]))
      "Use the Quickshell build that recognizes WirePlumber virtual microphones.";
    assert lib.assertMsg (
      shotlock != null && shotlock.enable
      && builtins.hashFile "sha256" shotlock.source == builtins.hashFile "sha256" ../config/quickshell/Shotlock.qml
    ) "Deploy the stock Quickshell Shotlock picker.";
    assert lib.assertMsg profile.config.boot.loader.limine.enableNg
      "Enable boot.loader.limine.enableNg to use the supported Limine installer.";
    assert lib.assertMsg (
      (directory.bold or false) && (directory.fg or null) == "blue"
      && (fetch.display.color.title or null) == palette.accentInfo
    ) "Use bold cobalt folders in Yazi and the information color for the Fastfetch title.";
    assert lib.assertMsg (
      (fetch.logo.padding.left or 0) > 0
      && fetch.logo.padding.left == fetch.logo.padding.right
      && fetch.logo.height + 2 * (fetch.logo.padding.top or 0) == builtins.length fetch.modules
    ) "Center the Fastfetch emblem beside the system information with equal side margins.";
    assert lib.assertMsg (
      lib.hasInfix "gtk-interface-color-scheme=dark" gtk4
      && !lib.hasInfix "gtk-application-prefer-dark-theme" gtk4
      && !lib.hasInfix "@define-color" files."gtk-4.0/gtk.css".text
    ) "Use current GTK 4 color preferences and CSS custom properties.";
    assert lib.assertMsg (
      lib.any (hold: lib.hasInfix "kh-splash-hold /run/plymouth/pid 15" hold)
        (profile.config.systemd.services.plymouth-quit.serviceConfig.ExecStartPre or [ ])
    ) "Hold the boot splash for 15 seconds before Plymouth quits.";
    assert lib.assertMsg (
      lib.any (package: (package.pname or "") == "qtmultimedia") profile.config.services.displayManager.sddm.extraPackages
    ) "The sign-in screen needs QtMultimedia for its menu sounds.";
    assert lib.assertMsg (
      let command = profile.config.services.displayManager.sddm.wayland.compositorCommand; in
      lib.hasInfix "--shell=kiosk" command && !lib.hasPrefix (lib.getExe profile.pkgs.weston) command
    ) "Run the sign-in screen on the Weston build that keeps each window on the screen it asks for.";
    assert lib.assertMsg (
      lib.elem "quiet" profile.config.boot.kernelParams && profile.config.boot.consoleLogLevel == 3
      && lib.elem "rd.systemd.show_status=auto" profile.config.boot.kernelParams
      && !lib.elem "quiet" profile.config.specialisation.recovery.configuration.boot.kernelParams
    ) "Keep boot messages off the splash, and keep them on the recovery entry, which has no splash.";
    assert lib.assertMsg (
      lib.any (package: (package.name or "") == "kh-sound-theme") home.home.packages
    ) "Install the Kingdom Hearts menu sounds without a manual staging step.";
    assert lib.assertMsg (
      let reload = home.home.activation.reloadSessionBus;
      in lib.elem "dconfSettings" reload.before
      && lib.elem "writeBoundary" reload.after
      && lib.hasInfix "org.freedesktop.DBus.ReloadConfig" reload.data
    ) "Reload a logged-in session bus before Home Manager loads dconf, so a first install from minimal NixOS finds the new dconf service.";
    assert lib.assertMsg (
      home.dconf.enable
      && (sound.event-sounds or true) == false
      && (sound.theme-name or null) == "kingdom-hearts"
      && lib.all (version:
        let settings = files."gtk-${version}.0/settings.ini".text;
        in lib.hasInfix "gtk-enable-event-sounds=false" settings
           && lib.hasInfix "gtk-sound-theme-name=kingdom-hearts" settings
      ) [ "3" "4" ]
    ) "Use matching event sound settings in the Wayland portal and GTK defaults.";
    builtins.seq toplevel.drvPath toplevel;
in {
  x86_64-linux = lib.mapAttrs profileCheck nixosConfigurations // {
    desktop-authentication =
      let
        inherit (nixosConfigurations.niri) config pkgs;
        reader = config.services.fprintd;
        pam = config.security.pam.services;
        policy = "share/polkit-1/actions/org.keepassxc.KeePassXC.policy";
        fcitx = "dbus-1/services/org.fcitx.Fcitx5.service";
        v = m: (nixosConfigurations.niri.extendModules { modules = [ m ]; }).config;
        fb = m: let c = v m; in
          assert !c.workstation.systemFcitxService && (c.home-manager.users.${desktopUser}.xdg.dataFile ? ${fcitx});
          "${c.environment.etc."dbus-1".source}/session.conf:${c.environment.etc."dbus-broker/session.conf".source}";
        fallbacks = map fb (map (b: { systemd.user.services.dbus-broker = b; }) [
          { serviceConfig.Environment = "X=1"; } { serviceConfig.UnsetEnvironment = "X"; }
          { serviceConfig.EnvironmentFile = "/e"; } { serviceConfig.PassEnvironment = "X"; }
          { environment.XDG_DATA_DIRS = "/o"; } { environment.XDG_DATA_HOME = "/o"; }
        ] ++ [
          { environment.profileRelativeSessionVariables.XDG_DATA_DIRS = lib.mkForce [ ]; }
          { environment.profiles = lib.mkForce [ "/etc/profiles/per-user/$USER" ]; }
        ]);
        u = config.home-manager.users.${desktopUser};
        s = (v { home-manager.users.${desktopUser}.home.packages = lib.mkForce [ u.i18n.inputMethod.package ]; }).home-manager.users.${desktopUser}.home.path;
        mx = pkgs.runCommand "m" {} "d=$out/share/dbus-1/services;mkdir -p $d;ln -s ${config.system.path}/share/dbus-1/services/ca.desrt.dconf.service $d/ca.desrt.dconf.service;printf '[D-BUS Service]\\nName=org.example.M\\nExec=/bin/true\\n'>$d/org.example.M.service";
      in
      assert reader.enable && !reader.enablePam;
      assert builtins.attrNames (lib.filterAttrs (_: s: s.fprintAuth) pam) == [ "swaylock" ];
      assert config.security.polkit.enable && !pam.swaylock.allowNullPassword;
      assert pam.swaylock.rules.auth.fprintd.settings == { max-tries = 1; timeout = 5; };
      assert builtins.elem pkgs.keepassxc u.home.packages && config.workstation.systemFcitxService;
      assert builtins.seq (fb { users.users.guest.isNormalUser = true; home-manager.users.guest.home.stateVersion = "24.11"; }) true;
      pkgs.runCommand "desktop-authentication" { } ''
        etc=${config.system.build.etc}/etc
        units=$etc/systemd/user
        homeUnits=${configFiles}/systemd/user
        awake=$homeUnits/workstation-awake.service
        unit=$units/dbus-broker.service.d/overrides.conf
        session=$etc/dbus-broker/session.conf
        XDG_RUNTIME_DIR="$TMPDIR" SYSTEMD_UNIT_PATH="$homeUnits:$units" \
          ${config.systemd.package}/bin/systemd-analyze --user --generators=no --man=no --recursive-errors=no \
          verify "$units/dbus-broker.service" "$units/dbus.socket" "$units/niri.service" \
            "$units/niri-shutdown.target" "$homeUnits/swayidle.service" "$awake"
        test "$homeUnits/graphical-session.target.wants/swayidle.service" -ef "$homeUnits/swayidle.service"
        for r in PartOf Requisite After; do grep -Fxq "$r=graphical-session.target" "$awake"; done
        ! grep -Eq '^(WantedBy|RequiredBy)=' "$awake"
        grep -Fxq 'BindsTo=graphical-session.target' "$units/niri.service"
        grep -Eq '^Conflicts=([^ ]+ )*graphical-session[.]target( |$)' "$units/niri-shutdown.target"
        grep -Fxq 'X-ReloadIfChanged=true' "$unit"
        l=$etc/dbus-broker/launch; grep -Fxq "ExecStart=$(realpath "$l") ${config.services.dbus.brokerPackage}/bin/dbus-broker-launch --scope user --config-file=/etc/dbus-broker/session.conf" "$unit"
        d=/opt:/etc/profiles/per-user/a/share; w=/run/current-system/sw/share
        for i in "$d" "$d:$w" "$w:$d" /o; do test "$(XDG_DATA_DIRS="$i" "$l" printenv XDG_DATA_DIRS)" = "''${i%:$w}"; done
        test -z "$(env -u XDG_DATA_DIRS "$l" printenv XDG_DATA_DIRS || :)" -a ! -e ${s}/share/${fcitx} -a -x ${s}/bin/fcitx5
        grep -Fq '<servicedir>${mx}/share/dbus-1/services</servicedir>' ${(v { services.dbus.packages = lib.mkAfter [ mx ]; }).environment.etc."dbus-broker/session.conf".source}
        ! grep -Fq 'eavesdrop=' "$session"
        f() { sed -e 's/ send_destination="\*" eavesdrop="true"/ send_destination="*"/' -e 's/<allow eavesdrop="true"/<allow receive_sender="*"/' "$1"; }
        f "$etc/dbus-1/session.conf" > e
        for p in ${lib.escapeShellArgs fallbacks}; do f "''${p%%:*}" | cmp - "''${p#*:}"; done
        ${pkgs.python3}/bin/python3 -IB -c 'import sys,xml.etree.ElementTree as x;from pathlib import Path as P;e,a,p=map(P,sys.argv[1:]);r=e.read_bytes();ns=x.fromstring(r).findall("servicedir");assert any(n.text==str(p) for n in ns);[r:=r.replace(f"<servicedir>{d}</servicedir>".encode(),b"") for n in ns if(d:=P(n.text))!=p and(fs:=list(d.glob("*.service")))and all(f.is_file()and(p/f.name).resolve()==f.resolve()for f in fs)];assert a.read_bytes()==r' e "$session" ${config.system.path}/share/dbus-1/services
        rules=${config.environment.etc."pam.d/swaylock".source}
        awk '
          $1 == "auth" && $2 == "sufficient" && $3 ~ /\/pam_unix[.]so$/ { password = NR }
          $1 == "auth" && $2 == "sufficient" && $3 ~ /\/pam_fprintd[.]so$/ { finger = NR }
          $1 == "auth" && $2 == "required" && $3 ~ /\/pam_deny[.]so$/ { deny = NR }
          END { exit !(password && password < finger && finger < deny) }
        ' "$rules"
        grep -F '${reader.package}/lib/security/pam_fprintd.so max-tries=1 timeout=5 ' "$rules"
        service=${reader.package}/lib/systemd/system/fprintd.service
        grep -Fx 'Type=dbus' "$service"
        grep -Fx 'BusName=net.reactivated.Fprint' "$service"
        grep -Fx 'Name=net.reactivated.Fprint' ${reader.package}/share/dbus-1/system-services/net.reactivated.Fprint.service
        grep -Fi 'usb:v27C6p6584*' ${pkgs.libfprint}/lib/udev/hwdb.d/*libfprint*.hwdb
        cmp ${pkgs.keepassxc}/${policy} ${config.system.path}/${policy}
        grep -F 'id="org.keepassxc.KeePassXC.unlockDatabase"' ${config.system.path}/${policy}
        grep -F '<allow_active>auth_self</allow_active>' ${config.system.path}/${policy}
        printf '%s\n' 'Lock password first, fingerprint second, deny last. Stock KeePassXC policy installed.' > "$out"
      '';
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
          extraModules = [
            ({ pkgs, ... }: {
              hardware.cpu.intel.updateMicrocode = true;
              hardware.graphics.extraPackages = [ pkgs.vpl-gpu-rt ];
            })
          ];
          hardwareModule = {
            users.users.alex.home = "/srv/home/alex";
            services.fprintd.enable = false;
            fileSystems."/" = { device = "/dev/disk/by-label/consumer-root"; fsType = "ext4"; };
            fileSystems."/boot" = { device = "/dev/disk/by-label/consumer-esp"; fsType = "vfat"; };
          };
        });
        cfg = host.config;
        home = cfg.home-manager.users.alex;
        amdHost = mkWorkstation (settings // {
          login = "sam";
          hostName = "workstation-amd";
          systemStateVersion = "24.11";
          extraModules = [
            {
              hardware.cpu.amd.updateMicrocode = true;
              workstation.development.enable = false;
              services.dbus.implementation = "dbus";
              security.pam.services.sudo.fprintAuth = true;
              boot.loader.limine.enable = false;
              boot.loader.systemd-boot.enable = true;
              networking.networkmanager.enable = true;
              networking.wireless.iwd.enable = false;
            }
          ];
          hardwareModule = {
            fileSystems."/" = { device = "/dev/disk/by-label/nixos"; fsType = "ext4"; };
            fileSystems."/boot" = { device = "/dev/disk/by-label/ESP"; fsType = "vfat"; };
          };
        });
        amdCfg = amdHost.config;
        thinkpad = nixosConfigurations.niri;
        withoutIntelMicrocode = thinkpad.extendModules {
          modules = [ { hardware.cpu.intel.updateMicrocode = false; } ];
        };
        intelMedia = [ "intel-media-driver" "vpl-gpu-rt" ];
        intelPackages = system: lib.sort builtins.lessThan
          (lib.filter (name: builtins.elem name intelMedia)
            (map lib.getName system.config.hardware.graphics.extraPackages));
      in
      assert intelPackages thinkpad == intelMedia;
      assert intelPackages withoutIntelMicrocode == intelMedia;
      assert intelPackages host == intelMedia;
      assert intelPackages amdHost == [ ];
      assert lib.all (system:
        let
          inherit (system) config;
          policy = config.services.logind.settings.Login;
        in config.hardware.enableRedistributableFirmware && config.services.fwupd.enable
          && config.hardware.graphics.enable && policy.HandleLidSwitch == "suspend"
          && policy.HandleLidSwitchDocked == "ignore" && policy.HandlePowerKey == "suspend"
      ) [ thinkpad host amdHost ];
      assert builtins.attrNames self.nixosConfigurations == [ "niri" "nixos" ];
      assert lib.all (shell: self.devShells.x86_64-linux ? ${shell}) [ "embedded" "rust-embedded" "zephyr" "native" ];
      assert lib.any (package: lib.getName package == "gcc-wrapper") cfg.environment.systemPackages
        && lib.any (package: lib.getName package == "rust-analyzer") cfg.environment.systemPackages;
      assert lib.all (outputs: builtins.attrNames outputs == [ "x86_64-linux" ])
        [ self.apps self.checks self.devShells self.packages ];
      assert self.apps.x86_64-linux.install.program
        == "${self.packages.x86_64-linux.workstation-install}/bin/workstation-install";
      assert host.pkgs.stdenv.hostPlatform.system == "x86_64-linux";
      assert !(builtins.tryEval settings.login).success;
      assert !(builtins.tryEval settings.systemStateVersion).success;
      assert settings.hostName == "workstation" && settings.extraModules == [ ];
      assert cfg.networking.hostName == "workstation";
      assert cfg.fileSystems."/".fsType == "ext4" && cfg.fileSystems."/".device == "/dev/disk/by-label/consumer-root";
      assert cfg.fileSystems."/boot".device == "/dev/disk/by-label/consumer-esp";
      assert !(cfg.fileSystems ? "/home") && !(cfg.fileSystems ? "/nix");
      assert lib.all (swap: swap.device != "/dev/disk/by-label/swap") cfg.swapDevices;
      assert cfg.system.stateVersion == "24.05" && home.home.stateVersion == "25.05";
      assert !cfg.security.pam.services.swaylock.fprintAuth;
      assert !lib.hasInfix "pam_fprintd" cfg.security.pam.services.swaylock.text;
      assert cfg.users.users.alex.isNormalUser && home.home.homeDirectory == "/srv/home/alex";
      assert cfg.services.lvm.enable && cfg.boot.initrd.services.lvm.enable;
      assert !nixosConfigurations.niri.config.services.lvm.enable;
      assert !(cfg.users.users ? gluppler) && builtins.attrNames cfg.home-manager.users == [ "alex" ];
      assert cfg.users.mutableUsers && cfg.services.displayManager.sddm.enable;
      assert cfg.systemd.services ? "home-manager-alex";
      assert home.xdg.configFile ? "niri/config.kdl";
      assert amdCfg.networking.hostName == "workstation-amd";
      assert amdCfg.hardware.cpu.amd.updateMicrocode;
      assert lib.hasInfix "pam_fprintd.so" amdCfg.security.pam.services.sudo.text;
      assert !amdCfg.security.pam.services.polkit-1.fprintAuth;
      assert lib.hasInfix ''require("workstation.debugger").setup("gdb", "dlv")'' amdCfg.home-manager.users.sam.programs.neovim.initLua;
      assert amdCfg.boot.loader.systemd-boot.enable && !amdCfg.boot.loader.limine.enable;
      assert amdCfg.networking.networkmanager.enable && !amdCfg.networking.wireless.iwd.enable;
      assert !(amdCfg.environment.etc ? "dbus-broker/session.conf");
      assert !(amdCfg.systemd.user.services ? dbus-broker);
      assert !amdCfg.workstation.systemFcitxService;
      assert amdCfg.home-manager.users.sam.xdg.dataFile ? "dbus-1/services/org.fcitx.Fcitx5.service";
      assert !amdCfg.networking.useNetworkd && !amdCfg.systemd.network.enable;
      assert cfg.networking.useNetworkd && cfg.systemd.network.enable;
      assert cfg.workstation.keepGenerations == 1 && cfg.boot.loader.limine.maxGenerations == 1;
      assert amdCfg.boot.loader.systemd-boot.configurationLimit == 1 && cfg.nix.gc.automatic && cfg.nix.gc.dates == [ "weekly" ];
      assert lib.hasInfix "--delete-generations" cfg.system.activationScripts.pruneGenerations.text;
      assert
        let
          wifi = home: (lib.findFirst (package: (package.name or "") == "wifi-setup") { text = ""; } home.home.packages).text;
          backend = home: (builtins.fromJSON
            (builtins.unsafeDiscardStringContext home.xdg.configFile."quickshell/palette.json".text)).networkManager;
          amdHome = amdCfg.home-manager.users.sam;
        in lib.hasInfix "iwctl" (wifi home) && lib.hasInfix "nmtui" (wifi amdHome)
          && !(backend home) && backend amdHome;
      builtins.seq cfg.system.build.toplevel.drvPath
        (builtins.seq amdCfg.system.build.toplevel.drvPath (host.pkgs.runCommand "consumer-install" { } ''
          installer=${self.apps.x86_64-linux.install.program}
          test -x "$installer"
          size=$(wc -c < "$installer")
          echo "workstation-install $size bytes"
          test "$size" -le 65536
          printf ok > "$out"
        ''));
    editor-workflows =
      let
        profile = nixosConfigurations.niri;
        home = profile.config.home-manager.users.${desktopUser};
        palette = import ../theme/kingdom-hearts/palette.nix;
      in profile.pkgs.runCommand "editor-workflows" {
        nativeBuildInputs = [ home.programs.neovim.finalPackage ] ++ (with profile.pkgs; [ stdenv.cc clang-tools rustc go gopls ]);
      } ''
        export HOME="$TMPDIR" GOPROXY=off GOTOOLCHAIN=local XDG_CONFIG_HOME="$TMPDIR/config"
        mkdir -p "$XDG_CONFIG_HOME/gdb"
        printf 'set disable-randomization off\n' > "$XDG_CONFIG_HOME/gdb/gdbinit"
        mkdir project
        cd project
        printf 'module example.org/editor\n\ngo 1.22\n' > go.mod
        printf 'package main\nvar value int = "invalid"\nfunc main() {}\n' > main.go
        mkdir native go-debug
        cat > native/main.c <<'EOF'
        int main(void)
        {
          int value = 40;
          value += 2;
          return value == 42 ? 0 : 1;
        }
        EOF
        cc -g -O0 native/main.c -o native/debuggee
        cp native/main.c native/main.cpp
        c++ -g -O0 native/main.cpp -o "native/cpp example"
        cat > native/main.rs <<'EOF'
        fn main() {
            let mut value = 40;
            value += 2;
            assert_eq!(value, 42);
        }
        EOF
        rustc -g -C opt-level=0 native/main.rs -o native/rust-example
        ${lib.getExe profile.pkgs.gdb} -nx --batch -ex 'set architecture arm' -ex 'python import gdb.dap'
        cat > go-debug/main.go <<'EOF'
        package main

        func main() {
          value := 40
          value += 2
          if value != 42 {
            panic(value)
          }
        }
        EOF
        export XDG_DATA_HOME="${home.home-files}/.local/share"
        if ! nvim --headless -i NONE --cmd 'set loadplugins' --cmd 'set rtp^=${home.home-files}/.config/nvim' \
          -u ${home.xdg.configFile."nvim/init.lua".source} \
          -l ${./tests/editor.lua} ${lib.escapeShellArg palette.accentGold} > "$out" 2>&1; then
          cat "$out"
          if test -f "$HOME/.local/state/nvim/dap.log"; then tail -100 "$HOME/.local/state/nvim/dap.log"; fi
          exit 1
        fi
        if grep -iE 'deprecat|error detected|warning:' "$out"; then exit 1; fi
        grep -F 'live Go diagnostics passed' "$out"
        grep -F 'C, C++, Rust and Go stopped at source breakpoints' "$out"
        grep -F 'One clangd for the Makefile project, none for the loose file' "$out"
      '';
    media-playback =
      let
        inherit (nixosConfigurations.niri) pkgs config;
        home = config.home-manager.users.${desktopUser};
      in pkgs.runCommand "media-playback" {
        nativeBuildInputs = [ home.programs.mpv.finalPackage pkgs.dbus pkgs.playerctl pkgs.python3 ];
      } ''
        export HOME="$TMPDIR" XDG_RUNTIME_DIR="$TMPDIR/run"
        mkdir -m 700 "$XDG_RUNTIME_DIR"
        mkdir -p "$HOME/.config/mpv"
        cp ${home.xdg.configFile."mpv/mpv.conf".source} "$HOME/.config/mpv/mpv.conf"
        timeout 90 dbus-run-session --config-file=${pkgs.dbus}/share/dbus-1/session.conf \
          -- python3 -IB ${./tests/mpv.py} > "$out"
      '';
    removable-boot-lsblk =
      let pkgs = nixosConfigurations.niri.pkgs;
      in pkgs.runCommand "removable-boot-lsblk" { } ''
        ${pkgs.python3}/bin/python3 -IB ${./check-removable-boot.py} ${pkgs.util-linux}/bin/lsblk ${../modules/system/removable-boot.py} --columns-only > "$out"
      '';
    limine-menu =
      let
        inherit (nixosConfigurations.niri) pkgs config;
        limine = config.boot.loader.limine;
        font = limine.additionalFiles."limine/kh-menu.f16";
        wallpaper = builtins.head limine.style.wallpapers;
      in pkgs.runCommand "limine-menu" {
        nativeBuildInputs = [ (pkgs.python3.withPackages (p: [ p.pillow ])) ];
      } ''
        python3 -IB - > "$out" <<'PY'
        import hashlib, json, runpy
        from pathlib import Path
        from PIL import Image

        launcher = Path("${config.system.build.installBootLoader}")
        settings = runpy.run_path("${./system-artifact-size.py}")["installer_settings"](launcher)
        menu = json.loads(settings.read_bytes())
        assert menu["validateChecksums"]
        assert menu["additionalFiles"]["limine/kh-menu.f16"] == "${font}"
        assert menu["wallpapers"] == ["${wallpaper}"]
        font = Path("${font}").read_bytes()
        digest = hashlib.blake2b(font).hexdigest()
        settings = dict(line.split(": ", 1) for line in menu["globalConfig"].splitlines() if line)
        assert settings["term_font"] == f"boot():/limine/kh-menu.f16#{digest}"
        assert settings["term_font_spacing"] == "1" and "term_font_scale" not in settings
        assert settings["term_margin"] == "32" and settings["term_margin_gradient"] == "0"
        assert settings["term_background"] == "ff" + settings["backdrop"]
        assert settings["default_entry"] == "1" and settings["interface_help_hidden"] == "no"
        assert len(font) == 4096
        cells = [font[i:i+16] for i in range(0, len(font), 16)]
        assert len(set(cells[32:127])) == 95 and not any(cells[32])
        shortcut, digit = cells[ord("S")], cells[ord("5")]
        assert sum((a ^ b).bit_count() for a, b in zip(shortcut, digit)) >= 16
        assert all(any(cells[i]) for i in (179, 192, 195, 196))
        with Image.open("${wallpaper}") as art:
            assert art.format == "JPEG" and art.size == (3840, 2160), art.size
            assert not art.info.get("progressive")
            art.load()
        print("Limine menu", len(font), "font bytes", Path("${wallpaper}").stat().st_size, "art bytes")
        PY
      '';
    plymouth-scene =
      let
        inherit (nixosConfigurations.niri) pkgs config;
        theme = packageNamed "kh-plymouth-theme" config.boot.plymouth.themePackages;
        initrdThemes = config.boot.initrd.systemd.contents."/etc/plymouth/themes".source;
        variant = args:
          let
            profile = nixosConfigurations.niri.extendModules args;
            package = packageNamed "kh-plymouth-theme" profile.config.boot.plymouth.themePackages;
          in "${package}/share/plymouth/themes/kingdom-hearts";
        gallery = variant { modules = [ { workstation.khBoot.splashStyle = "gallery"; } ]; };
        still = variant { modules = [ { workstation.khBoot.enableIllustrationReveal = false; } ]; };
        recolored = variant {
          specialArgs.plymouthOpening = (import ../theme/kingdom-hearts/palette.nix).plymouthOpening // {
            paper = "#d9f0ff";
            promptInk = [ 0.61 0.21 0.37 ];
          };
        };
        ply = config.boot.plymouth.package;
        fonts = pkgs.callPackage ../pkgs/recollection-stock-typography { };
      in pkgs.runCommandCC "plymouth-scene" {
        nativeBuildInputs = [ pkgs.xvfb-run (pkgs.python3.withPackages (p: [ p.pillow ])) ];
        buildInputs = [ pkgs.libxkbcommon ];
        FONTCONFIG_FILE = pkgs.makeFontsConf { fontDirectories = [ fonts ]; };
        preferLocalBuild = true;
      } ''
        src=${ply.src}/src
        dir=${initrdThemes}/kingdom-hearts
        for root in ${config.environment.etc."plymouth/themes".source} ${initrdThemes}; do
          descriptor="$root/kingdom-hearts/kingdom-hearts.plymouth"
          imageDir=$(sed -n 's/^ImageDir=//p' "$descriptor")
          for file in ${theme}/share/plymouth/themes/kingdom-hearts/*.png; do
            cmp "$file" "$imageDir/$(basename "$file")"
            cmp "$file" "$root/kingdom-hearts/$(basename "$file")"
          done
          grep -Fxq 'ScriptFile=/etc/plymouth/themes/kingdom-hearts/kingdom-hearts.script' "$descriptor"
          cmp "$root/kingdom-hearts/kingdom-hearts.script" ${theme}/share/plymouth/themes/kingdom-hearts/kingdom-hearts.script
        done
        grep -Fxq "ImageDir=$dir" "$dir/kingdom-hearts.plymouth"
        cc -Os -s -Wall -Werror -I"$src" -I"$src/plugins/splash/script" \
          -I"$src/libply" -I"$src/libply-splash-core" -I"$src/libply-splash-graphics" \
          -D_GNU_SOURCE -DPLYMOUTH_PLUGIN_PATH='"${ply}/lib/plymouth/"' -Wl,--export-dynamic \
          "$src/libply-splash-core/ply-renderer.c" "$src/libply-splash-graphics/ply-label.c" \
          ${./tests/plymouth-scene.c} -L${ply}/lib -Wl,-rpath,${ply}/lib/plymouth \
          ${ply}/lib/plymouth/script.so -lply-splash-graphics -lply-splash-core -lply -o scene
        stat -c '%s renderer bytes' scene
        test "$(stat -c %s scene)" -le 65536
        export HOME="$TMPDIR" XDG_RUNTIME_DIR="$TMPDIR/run" GDK_BACKEND=x11
        mkdir -m 700 "$XDG_RUNTIME_DIR" "$out"
        grep -Fxq 'DeviceScale=1' ${config.environment.etc."plymouth/plymouthd.conf".source}
        export PLYMOUTH_FORCE_SCALE=1
        for size in 1920x1080 2560x1440 3840x2160; do
          for mode in opening interrupt title-interrupt alternate still late shutdown; do
            art="$dir"
            if [ "$mode" = still ]; then art=${still}; fi
            timeout 20 xvfb-run -a -s "-screen 0 ''${size}x24 -nolisten tcp" \
              ./scene "$art/kingdom-hearts.script" "$art" "$mode"
          done
          cmp delayed-pan upper
          cmp delayed-title title
          cmp shutdown title
          cmp masked password
          cmp title-masked password
          cmp title-resumed title
          python3 -IB ${./tests/plymouth-opening.py} "$size" "$out" "$dir"
        done
        PLY_CREATE_FAKE_MULTI_HEAD_SETUP=1 timeout 20 xvfb-run -a -s "-screen 0 1440x600x24 -nolisten tcp" \
          ./scene "$dir/kingdom-hearts.script" "$dir" split
        python3 -IB - <<'PYTHON'
        from pathlib import Path
        from PIL import Image, ImageChops

        def prompt(name, size):
            return Image.frombytes("RGB", size, Path(name).read_bytes(), "raw", "BGRX")

        large = prompt("primary", (800, 600))
        small = prompt("secondary", (640, 480))
        assert not ImageChops.difference(large.crop((80, 60, 720, 540)), small).getbbox()
        bounds = small.convert("L").point(lambda v: 255 if v < 200 else 0).getbbox()
        assert bounds and 45 <= bounds[0] <= 65 and bounds[1] < 240 < bounds[3], bounds
        PYTHON
        mkdir recolored
        art=${recolored}
        (cd recolored && timeout 20 xvfb-run -a -s "-screen 0 1920x1080x24 -nolisten tcp" \
          ../scene "$art/kingdom-hearts.script" "$art" interrupt)
        python3 -IB - "$art/wordmark.png" <<'PYTHON'
        from pathlib import Path
        import sys
        from PIL import Image

        paper = (217, 240, 255)
        ink = (156, 54, 94)
        with Image.open(sys.argv[1]) as wordmark:
            assert wordmark.convert("RGB").getpixel((0, 0)) == paper
        for name in ("password", "question"):
            data = (Path("recolored") / name).read_bytes()
            frame = Image.frombytes("RGB", (1920, 1080), data, "raw", "BGRX")
            for point in ((0, 0), (1919, 1079)):
                actual = frame.getpixel(point)
                assert all(abs(a - b) <= 1 for a, b in zip(actual, paper)), (name, point, actual)
            for top, bottom in ((435, 535), (540, 630)):
                pixels = frame.crop((100, top, 920, bottom)).getcolors(82000)
                assert any(all(abs(a - b) <= 12 for a, b in zip(pixel, ink)) for _, pixel in pixels), (name, top)
        PYTHON
        dir=${gallery}
        mkdir "$out/gallery"
        timeout 20 xvfb-run -a -s "-screen 0 2560x1440x24 -nolisten tcp" \
          ./scene "$dir/kingdom-hearts.script" "$dir"
        mkdir panel
        (cd panel && timeout 20 xvfb-run -a -s "-screen 0 1920x1080x24 -nolisten tcp" \
          ../scene "$dir/kingdom-hearts.script" "$dir")
        python3 -IB - "$out/gallery" "$dir/emblem.png" <<'PY'
        from hashlib import sha256
        from pathlib import Path
        import sys
        from PIL import Image

        output = Path(sys.argv[1])
        with Image.open(sys.argv[2]) as emblem:
            alpha = emblem.convert("RGBA").getchannel("A")
            assert alpha.size == (960, 540)
            left, top, right, bottom = alpha.getbbox()
            assert left > 0 and top > 0 and right < alpha.width and bottom < alpha.height
            coverage = alpha.histogram()
            assert coverage[0] > alpha.width * alpha.height // 2
            assert coverage[255] > 20000 and sum(coverage[1:255]) > 2000
        for name, limit in (("third", 215), ("fourth", 105)):
            data = (Path("panel") / name).read_bytes()
            frame = Image.frombytes("RGB", (1920, 1080), data, "raw", "BGRX")
            overlap = frame.crop((840, 487, 930, 668)).convert("L")
            assert overlap.getextrema()[0] < limit, (name, "crest hides illustration")
        illustrations = set()
        for name, progress in (("initial", 0), ("launch", .38), ("second", .82),
                               ("third", .88), ("fourth", .94), ("prompt", None), ("ready", 1)):
            data = Path(name).read_bytes()
            assert len(data) == 2560 * 1440 * 4
            frame = Image.frombytes("RGB", (2560, 1440), data, "raw", "BGRX")
            assert frame.crop((200, 240, 1180, 860)).convert("L").getextrema()[0] < 100
            plate = frame.crop((1350, 0, 2560, 1440)).convert("L")
            if name == "prompt":
                assert plate.getextrema()[0] > 240
                assert frame.crop((210, 920, 1170, 980)).convert("L").getextrema()[0] > 240
                assert frame.crop((100, 980, 1300, 1280)).convert("L").getextrema()[0] < 100
            else:
                assert plate.getextrema()[0] < 220
                illustrations.add(sha256(plate.tobytes()).digest())
                x = 269 + int(844 * progress)
                assert frame.crop((x - 36, 920, x + 36, 948)).convert("L").getextrema()[0] < 130
                for offset in (86, 448, 620, 769):
                    if abs(269 + offset - x) <= 45:
                        continue
                    red, _, blue = frame.getpixel((269 + offset, 955))
                    assert (blue - red > 85) == (offset < 844 * progress), (name, offset, red, blue)
            frame.save(output / (name + ".png"))
        assert len(illustrations) == 5
        PY
      '';
    system-artifact-size =
      let
        inherit (nixosConfigurations.niri) pkgs config;
        plymouth = packageNamed "kh-plymouth-theme" config.boot.plymouth.themePackages;
        sddm = packageNamed "kh-sddm-theme" config.services.displayManager.sddm.extraPackages;
        vpn = packageNamed "vpn-switch" config.environment.systemPackages;
        removable = packageNamed "kh-boot-usb" config.environment.systemPackages;
      in pkgs.runCommand "system-artifact-size" { } ''
        ${pkgs.python3}/bin/python3 -IB ${./system-artifact-size.py} \
          ${plymouth}/share/plymouth/themes/kingdom-hearts ${sddm}/share/sddm/themes/kingdom-hearts \
          ${config.system.build.etc}/etc ${vpn}/bin/vpn-switch ${removable}/bin/kh-boot-usb \
          ${../modules/system/removable-boot.py} ${config.system.build.installBootLoader} > "$out"
      '';
    fastfetch-terminal =
      let
        inherit (nixosConfigurations.niri) pkgs config;
        home = config.home-manager.users.${desktopUser};
      in pkgs.runCommand "fastfetch-terminal" {
        nativeBuildInputs = [
          pkgs.bashInteractive pkgs.python3 home.programs.fastfetch.package home.programs.tmux.package
        ];
        TERMINFO_DIRS = "${pkgs.foot.terminfo}/share/terminfo:${pkgs.ncurses}/share/terminfo";
      } ''
        python3 -IB ${./tests/fastfetch_tmux.py} ${configFiles} > "$out"
      '';
    desktop-config-size =
      let
        profile = nixosConfigurations.niri;
        home = profile.config.home-manager.users.${desktopUser};
        yaziPreset = "${profile.pkgs.yazi-unwrapped.srcs.code_src}/yazi-config/preset/theme-dark.toml";
        journal = toString home.workstation.journal.ja;
        archive = packageNamed profile.pkgs.file-roller.name home.home.packages;
        archiveClosure = profile.pkgs.closureInfo { rootPaths = [ archive ]; };
        network = packageNamed "workstation-network-status" home.home.packages;
        refresh = profile.pkgs.callPackage ../config/quickshell/refresh.nix { };
        keepAwake = packageNamed "workstation-keep-awake" home.home.packages;
        stageAssets = packageNamed "kh-stage-assets" home.home.packages;
        language = packageNamed "workstation-language" home.home.packages;
        launcher = packageNamed "kh-packages" home.home.packages;
      in profile.pkgs.runCommand "desktop-config-size" {
        dconfSettings = home.home.activation.dconfSettings.data;
      } ''
        input=${home.i18n.inputMethod.package}; s=share/dbus-1/services/org.fcitx.Fcitx5.service
        test -x "$input/bin/fcitx5-remote" -a ! -e ${home.home-files}/.local/$s -a ! -e ${home.home.path}/$s
        test ${profile.config.system.path}/$s -ef "$input/$s"
        grep -Fxq "Exec=$input/bin/fcitx5" ${profile.config.system.path}/$s
        grep -Fxq 'Hidden=true' ${configFiles}/autostart/org.fcitx.Fcitx5.desktop
        test ! -e ${configFiles}/systemd/user/fcitx5-daemon.service
        grep -Fq "Alt+Shift+Space repeat=false { spawn \"$input/bin/fcitx5-remote\" \"-t\"; }" ${configFiles}/niri/config.kdl
        grep -Fxq 'Name=keyboard-us' ${configFiles}/fcitx5/profile
        grep -Fxq 'DefaultIM=mozc' ${configFiles}/fcitx5/profile
        grep -Fxq 'Name=mozc' ${configFiles}/fcitx5/profile
        awk '
          /^\[/ { triggers = ($0 == "[Hotkey/TriggerKeys]"); found += triggers }
          triggers && /=/ { exit 1 }
          END { if (found != 1) exit 1 }
        ' ${configFiles}/fcitx5/config
        grep -Fxq 'ShareInputState=All' ${configFiles}/fcitx5/config
        grep -Fxq 'ActiveByDefault=False' ${configFiles}/fcitx5/config
        grep -Fxq 'Theme=kingdom-hearts' ${configFiles}/fcitx5/conf/classicui.conf
        test -x ${profile.pkgs.wireplumber}/bin/wpexec
        ${profile.pkgs.lua}/bin/lua ${./tests/mic-mute.lua} ${configFiles}/niri/mic-mute.lua
        mkdir -p settings/bin
        ini=$(sed -n 's|^.*/bin/dconf load / < ||p' <<< "$dconfSettings")
        ln -s "$ini" settings/hm-dconf.ini
        ln -s ${home.programs.fastfetch.package}/bin/fastfetch settings/bin/fastfetch
        ln -s ${network}/bin/workstation-network-status settings/bin/workstation-network-status
        ln -s ${lib.getExe refresh} settings/bin/workstation-refresh-quickshell
        ln -s ${keepAwake}/bin/workstation-keep-awake settings/bin/workstation-keep-awake
        ln -s ${builtins.head home.systemd.user.services.swaylock.Service.ExecStart} settings/bin/kh-swaylock
        lockSettings="$PWD/settings/kh-swaylock-session.conf"
        (
          export XDG_STATE_HOME="$TMPDIR/lock-test"
          mkdir -p "$XDG_STATE_HOME/workstation"
          cd "$XDG_STATE_HOME/workstation"
          substitute ${builtins.head home.systemd.user.services.swaylock.Service.ExecStart} print-lock \
            --replace-fail 'exec ${lib.getExe home.programs.swaylock.package}' 'printf "%s\n"' \
            --replace-fail '${lib.getExe profile.pkgs.niri} msg --json outputs' 'cat outputs'
          small='{"laptop":{"current_mode":null},"desk":{"current_mode":1,"modes":[{"width":3840,"height":2160},{"width":2560,"height":1440}]}}'
          large='{"desk":{"current_mode":0,"modes":[{"width":3840,"height":2160}]}}'
          for language in en ja; do
            echo "$language" > language
            echo title > lock-wallpaper
            bash print-lock > args
            mapfile -t defaults < args
            test "''${defaults[0]}" = --daemonize
            test "''${defaults[1]}" = --image
            test "''${defaults[3]}" = --config
            [[ "''${defaults[2]}" = *-kh-lock-backdrop-"$language"/title.png ]]
            test -s "''${defaults[2]}"
            config=''${defaults[4]}
            test -s "$config"
            if grep -q '^image=' "$config"; then exit 1; fi
            mv language saved-language
            ln -s saved-language language
            bash print-lock > linked
            cmp args linked
            rm language
            mv saved-language language
            rm lock-wallpaper
            bash print-lock > fallback
            cmp args fallback
            for invalid in personal ../other unknown $'boxart\nother'; do
              echo "$invalid" > lock-wallpaper
              bash print-lock > fallback
              cmp args fallback
            done
            for image in ${profile.pkgs.callPackage ../theme/kingdom-hearts/wallpapers.nix { }}/*.jpg; do
              basename "$image" .jpg > lock-wallpaper
              echo "$small" > outputs
              bash print-lock > selected
              mapfile -t scaled < selected
              [[ "''${scaled[2]}" = *-kh-lock-backdrop-en/canvas.png ]]
              test -s "''${scaled[2]}"
              test "''${scaled[5]}" = --effect-compose
              test "''${scaled[6]}" = "0,0;100%x100%;northwest;$image"
              test "''${scaled[7]}" = --effect-compose
              test "''${scaled[8]}" = "0,0;100%x100%;northwest;''${defaults[2]%/*}/overlay.png"
              echo "$large" > outputs
              bash print-lock > selected
              mapfile -t custom < selected
              test "''${custom[2]}" = "$image"
              test "''${custom[5]}" = --effect-compose
              test "''${custom[6]}" = "0,0;100%x100%;northwest;''${defaults[2]%/*}/overlay.png"
              test -s "''${defaults[2]%/*}/overlay.png"
            done
            mv lock-wallpaper saved-wallpaper
            ln -s saved-wallpaper lock-wallpaper
            bash print-lock > linked
            cmp selected linked
            : > outputs
            bash print-lock > fallback
            mapfile -t bounded < fallback
            test "''${bounded[2]}" = "''${scaled[2]}"
            rm lock-wallpaper
          done
          ln -s "$config" "$lockSettings"
        )
        ln -s ${stageAssets}/bin/kh-stage-assets settings/bin/kh-stage-assets
        ln -s ${language}/bin/workstation-language settings/bin/workstation-language
        ln -s ${launcher}/bin/kh-packages settings/bin/kh-packages
        ln -s ${launcher.update}/bin/kh-workstation-update settings/bin/kh-workstation-update
        ln -s ${home.programs.librewolf.finalPackage}/lib/librewolf/distribution/policies.json settings/policies.json
        ${profile.pkgs.python3}/bin/python3 -IB - ${yaziPreset} ${configFiles}/yazi/theme.toml <<'PYTHON'
        import ctypes, json, sys, tomllib
        from pathlib import Path

        stock, configured = (tomllib.loads(Path(p).read_text())["filetype"]["rules"] for p in sys.argv[1:])
        assert stock[-1] == {"url": "*/", "fg": "blue"}, "Pinned Yazi folder fallback changed"
        stock[-1]["bold"] = True
        assert configured == stock, "Yazi styles must preserve rule order and add bold only to ordinary folders"
        archive_paths = Path("${archiveClosure}/store-paths").read_text().splitlines()
        assert "${profile.pkgs.nautilus}" not in archive_paths, "File Roller must not install Nautilus"
        ctypes.CDLL("${archive}/lib/nautilus/extensions-4/libnautilus-fileroller.so")
        policies = json.loads(Path("settings/policies.json").read_text())["policies"]
        assert policies["SearchEngines"]["Default"] == "DuckDuckGo", "Unexpected LibreWolf search engine"
        PYTHON
        ${profile.pkgs.bash}/bin/bash ${./desktop-config-size.sh} ${configFiles} \
          ${lib.escapeShellArg (toString home.home-files)} ${lib.escapeShellArg journal} "$PWD/settings" > "$out"
        LC_ALL=C.UTF-8 ${lib.getExe home.programs.foot.package} --check-config --config=${configFiles}/foot/foot.ini
        (
          export XDG_CONFIG_HOME=${configFiles} XDG_CACHE_HOME="$TMPDIR/cache"
          ${prepareDesktopFonts}
          export FONTCONFIG_FILE="$TMPDIR/desktop-fonts.conf"
          check_family() {
            actual=$(${profile.pkgs.fontconfig}/bin/fc-match -f '%{family}' "$1")
            echo "$1 selected $actual"
            test "$actual" = "$2"
          }
          check_family monospace 'OpenMono Nerd'
          check_family monospace:charset=9aa8 'Noto Sans Mono CJK JP'
          check_family monospace:charset=100000 'ReCollection File Icons'
          check_family KHData:charset=41 KHData
          check_family KHData:charset=97f3 'Datascape JP'
          check_family KHData:charset=697d 'Noto Sans CJK JP'
        )
        cd ${configFiles}/xdg-desktop-portal-wlr
        chooser=${lib.getExe profile.pkgs.fuzzel}
        grep -Fx "chooser_cmd=$chooser --dmenu --config=$(readlink -f picker.ini)" config
        LC_ALL=C.UTF-8 "$chooser" --dmenu --config=picker.ini --check-config
      '';
    quickshell-qml =
      let
        inherit (nixosConfigurations.niri) config pkgs;
        home = config.home-manager.users.${desktopUser}.home;
        quickshell = lib.getExe (packageNamed pkgs.quickshell.name home.packages);
        fonts = packageNamed "recollection-stock-typography" config.fonts.packages;
        qmlImportPath = "${pkgs.qt6.qtdeclarative}/${pkgs.qt6.qtbase.qtQmlPrefix}";
      in pkgs.runCommand "quickshell-qml" {
        nativeBuildInputs = [ pkgs.qt6.qtdeclarative pkgs.python3 pkgs.jq ];
        LC_ALL = "C.UTF-8";
        FONTCONFIG_FILE = pkgs.makeFontsConf { fontDirectories = [ fonts ]; };
        QT_PLUGIN_PATH = "${pkgs.qt6.qtbase}/${pkgs.qt6.qtbase.qtPluginPrefix}";
        QML_DISABLE_DISK_CACHE = 1;
      } ''
        export XDG_CACHE_HOME="$TMPDIR/cache" XDG_RUNTIME_DIR="$TMPDIR/run"
        mkdir -m 700 "$XDG_CACHE_HOME" "$XDG_RUNTIME_DIR"
        for source in ${../config/quickshell}/*.qml ${../config/niri/Adapter.qml}; do
          qmlformat "$source" > /dev/null
        done
        mkdir -p dev/tests config
        cp ${./tests/WorkspaceChecks.qml} dev/tests/WorkspaceChecks.qml
        cp -r ${../config/quickshell} config/quickshell
        chmod -R u+w config/quickshell
        printf 'pragma Singleton\nimport QtQml\nQtObject {\n    property string code: "en"\n    function t(text) { return text }\n}\n' > config/quickshell/Lang.qml
        for qml in config/quickshell/*.qml; do
          name=$(basename "$qml" .qml)
          if [ "$name" = Lang ]; then echo "singleton Lang 1.0 Lang.qml"; else echo "$name 1.0 $name.qml"; fi
        done > config/quickshell/qmldir
        timeout 30 qml -a core -I ${qmlImportPath} dev/tests/WorkspaceChecks.qml
        cp ${./tests/WorkspaceStatusChecks.qml} dev/tests/WorkspaceStatusChecks.qml
        printf 'P3\n2 1\n255\n24 56 125 240 194 59\n' > dev/tests/cover.ppm
        printf 'P3\n1 2\n255\n24 56 125 240 194 59\n' > dev/tests/portrait.ppm
        printf 'P3\n1 1\n255\n24 56 125\n' > dev/tests/square.ppm
        cp ${./tests/command-menu-input.py} dev/tests/command-menu-input.py
        cp ${./tests/tst_CommandMenuInput.qml} dev/tests/tst_CommandMenuInput.qml
        cp ${./tests/tst_DashboardState.qml} config/quickshell/tst_DashboardState.qml
        cp ${./tests/tst_Shotlock.qml} config/quickshell/tst_Shotlock.qml
        cp ${./tests/tst_Wallpaper.qml} config/quickshell/tst_Wallpaper.qml
        ln -s ${pkgs.callPackage ../theme/kingdom-hearts/wallpapers.nix { }} config/quickshell/wallpapers
        ln -s ${pkgs.callPackage ../theme/kingdom-hearts/workspace-wallpaper.nix { }} config/quickshell/title.jpg
        cp ${./tests/tst_WorkspaceBar.qml} config/quickshell/tst_WorkspaceBar.qml
        cp ${./tests/tst_WorkspaceCalendar.qml} config/quickshell/tst_WorkspaceCalendar.qml
        ${prepareDesktopFonts}
        export QT_QPA_PLATFORM=offscreen QT_QUICK_BACKEND=software
        ${quickshell} --verbose --version 2>&1 | sed 's/^ *//' > features
        test -s ${./tests/quickshell-features.txt}
        while IFS= read -r feature; do
          grep -Fx "$feature" features || { echo "Expected $feature" >&2; exit 1; }
        done < ${./tests/quickshell-features.txt}
        MALLOC_CONF=stats_print:true,stats_print_opts:J ${quickshell} --version 2> default.json
        jq -e '.jemalloc.opt | .narenas == 2 and .tcache_max == 2048' default.json
        MALLOC_CONF=stats_print:true,stats_print_opts:J,narenas:7,tcache_max:8192 ${quickshell} --version 2> override.json
        jq -e '.jemalloc.opt | .narenas == 7 and .tcache_max == 8192' override.json
        echo '{"values":[1,2],"labels":["menu","設定"],"details":{"count":3}}' > adapter.json
        cp ${./tests/QuickshellJson.qml} dev/tests/QuickshellJson.qml
        HOME="$TMPDIR" JSON_TEST="$PWD/adapter.json" timeout 15 ${quickshell} --path "$PWD/dev/tests/QuickshellJson.qml"
        jq -e '. == {"values":[1,2,7],"labels":["menu","設定"],"details":{"count":3}}' adapter.json
        cp ${../config/niri/Adapter.qml} dev/tests/Adapter.qml
        cp ${../config/quickshell/TargetModel.qml} dev/tests/TargetModel.qml
        cp ${./tests/ShotlockQueue.qml} dev/tests/ShotlockQueue.qml
        HOME="$TMPDIR" NIRI_SOCKET="$XDG_RUNTIME_DIR/shotlock-test.sock" \
          timeout 15 ${quickshell} --path "$PWD/dev/tests/ShotlockQueue.qml" > queue.log 2>&1 || { cat queue.log; exit 1; }
        grep -F 'Shotlock queue recovered' queue.log
        for scale in 1 1.25 1.5; do
          XDG_CONFIG_HOME=${configFiles} FONTCONFIG_FILE="$TMPDIR/desktop-fonts.conf" \
            QT_FATAL_WARNINGS=1 QT_SCALE_FACTOR="$scale" timeout 30 qml -a gui -I ${qmlImportPath} dev/tests/WorkspaceStatusChecks.qml
          QT_SCALE_FACTOR="$scale" python3 -IB dev/tests/command-menu-input.py config/quickshell -I ${qmlImportPath}
          for test in DashboardState Shotlock Wallpaper WorkspaceBar WorkspaceCalendar; do
            QT_SCALE_FACTOR="$scale" timeout 30 qmltestrunner -input "config/quickshell/tst_$test.qml" -import ${qmlImportPath}
          done
        done
        cp ${./tests/notification-countdowns.py} dev/tests/notification-countdowns.py
        cp ${./tests/tst_NotificationCountdowns.qml} dev/tests/tst_NotificationCountdowns.qml
        python3 -IB dev/tests/notification-countdowns.py config/quickshell -I ${qmlImportPath}
        touch "$out"
      '';
  };
}
