{ pkgs, ... }:

{
  environment.systemPackages = [
    (pkgs.writeShellApplication {
      name = "kh-boot-usb";
      runtimeInputs = [ pkgs.util-linux pkgs.efibootmgr pkgs.systemd pkgs.mtools ];
      text = ''
        export KH_BOOT_USB_COMMAND="$0"
        exec ${pkgs.python3}/bin/python3 -IB ${./removable-boot.py} "$@"
      '';
    })
  ];
}
