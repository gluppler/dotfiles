{ config, lib, ... }:

let
  cfg = config.system.ultraLowRam;
in
{
  imports = [
    (lib.mkRemovedOptionModule [ "system" "ultraLowRam" "disableResidentQtShell" ]
      "Remove this setting. The workstation uses Quickshell and QML in every desktop profile.")
  ];

  options.system.ultraLowRam = {
    enable = lib.mkEnableOption "ultra-low KiB-oriented RAM footprint defaults" // {
      default = true;
    };
    minimalKernel = lib.mkOption {
      type = lib.types.bool;
      default = false;
    };
  };

  config = lib.mkIf cfg.enable (lib.mkMerge [
    {
      services.dbus.implementation = lib.mkDefault "broker";
      services.lvm.enable = lib.mkDefault false;
      services.udisks2.enable = lib.mkDefault false;

      services.journald.settings.Journal = {
        RuntimeMaxUse = lib.mkOverride 900 "4M";
        SystemMaxUse = lib.mkOverride 900 "64M";
      };

      boot.kernel.sysctl = {
        "vm.vfs_cache_pressure" = lib.mkOverride 900 100;
        "vm.dirty_background_ratio" = lib.mkDefault 3;
        "vm.dirty_ratio" = lib.mkDefault 8;
        "vm.page-cluster" = lib.mkDefault 0;
      };
    }
    (lib.mkIf cfg.minimalKernel {
      boot.kernelPatches = [
        {
          name = "ultra-low-ram-strip";
          patch = null;
          structuredExtraConfig = with lib.kernel; {
            DRM_AMDGPU = no;
            DRM_NOUVEAU = no;
            DRM_RADEON = no;
            INFINIBAND = no;
            SOUND_OSS_CORE = no;
            DEBUG_INFO = no;
            FTRACE = no;
            KPROBES = no;
          };
        }
      ];
    })
  ]);
}
