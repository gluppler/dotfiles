# MiB-Scale Memory & RSS Profiling

This guide covers offline Linux commands for verifying our **sub-GiB (hundreds of MiB)** idle RAM target on QEMU VMs and Intel laptops (such as the ThinkPad T14 Gen 2 Intel).

## System Memory & Process PSS

Measure system-wide idle memory and individual process Proportional Set Size (PSS) without double-counting shared libraries:

```sh
grep -E '^(MemTotal|MemAvailable|Cached|Buffers|SwapTotal|SwapFree):' /proc/meminfo
cat /proc/<pid>/smaps_rollup
ps -eo pid,comm,rss:10,vsz:10 --sort=-rss | head -n 20
zramctl
```

Use `MemTotal - MemAvailable` (converted to **MiB**) for system RAM usage and `Pss` from `smaps_rollup` for process groups (compositor, Quickshell, background services).

## Cgroup & Service Breakdown

```sh
systemd-cgtop -m -1
```

Keep optional daemons (`tailscaled`, `wg-quick`, `openvpn`) stopped when idle so background services do not erode the MiB budget.
