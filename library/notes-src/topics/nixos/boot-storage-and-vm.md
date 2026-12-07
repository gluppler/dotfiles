# Limine, Btrfs, LUKS2 & QEMU VM

## Bootloader & Filesystem Evaluation (D2 & D4)

::figure nixos-boot-chain

- **Primary evaluation target:** Limine UEFI (`boot.loader.limine.enable = true; boot.loader.limine.efiSupport = true;`) + LUKS2 root encryption + Btrfs (`compress=zstd`, `noatime`).
- **Documented fallback:** GRUB + ext4 if hardware or VM boot constraints require it.

## Local QEMU Evaluation on macOS (D5)

Evaluate NixOS configurations (`vm-niri` and `vm-mangowm`) inside local QEMU (`qemu-system-aarch64 -accel hvf`) without installing Nix on macOS:

```sh
qemu-system-aarch64 -M virt -accel hvf -cpu host -m 2048 -smp 4 \
  -bios /opt/homebrew/share/qemu/edk2-aarch64-code.fd \
  -drive if=virtio,file=nixos.qcow2,format=qcow2 \
  -device virtio-gpu-gl-pci -display cocoa
```

Measure settled idle RAM (`MemTotal - MemAvailable`) in MiB to verify the sub-GiB idle target (Decision 0015).
