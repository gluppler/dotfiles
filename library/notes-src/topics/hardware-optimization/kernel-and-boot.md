# Kernel, Boot Timing & Firmware

Measure boot stages and inspect firmware versions cleanly offline:

```sh
systemd-analyze
systemd-analyze blame | head -n 20
systemd-analyze critical-chain
fwupdmgr get-devices
```

Use `uname -r`, `lsmod`, and `dmesg --level=err,warn` to verify Intel Wi-Fi (`iwlwifi`), iGPU (`i915`), and suspend/resume drivers after kernel updates.
