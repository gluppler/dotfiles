# CPU, iGPU & Power Profiling

Inspect wakeups, C-states, Intel iGPU utilization, sleep states, and battery draw:

```sh
sudo powertop
sudo turbostat --Summary --interval 5
sudo intel_gpu_top
cat /sys/power/mem_sleep
cat /sys/class/power_supply/BAT0/power_now
```

On the ThinkPad T14 Gen 2 Intel (Tiger Lake), verify `s2idle` vs `deep` sleep behavior and ensure zero idle polling wakeups from Quickshell or compositor adapters.
