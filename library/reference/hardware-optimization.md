# Hardware profiling, power and filesystem checks

This note covers offline Linux commands for measuring memory, CPU/GPU power, firmware, and storage behavior on Intel laptops (such as the ThinkPad T14 Gen 2 Intel).

## System memory and process PSS

Measure system-wide idle memory and individual process Proportional Set Size without double-counting shared libraries:

```sh
grep -E '^(MemTotal|MemAvailable|Cached|Buffers|SwapTotal|SwapFree):' /proc/meminfo
cat /proc/<pid>/smaps_rollup
zramctl
```

Use `MemTotal - MemAvailable` for system RAM usage and `Pss` from `smaps_rollup` for process groups.

## CPU, iGPU and power profiling

Inspect wakeups, C-states, Intel iGPU utilization, sleep states, and firmware:

```sh
sudo powertop
sudo turbostat --Summary --interval 5
sudo intel_gpu_top
cat /sys/power/mem_sleep
fwupdmgr get-devices
```

## Btrfs and block storage inspection

Inspect Btrfs allocation, compression, and scrub status:

```sh
sudo btrfs filesystem df /
sudo btrfs filesystem usage /
sudo btrfs scrub status /
lsblk -f
```
