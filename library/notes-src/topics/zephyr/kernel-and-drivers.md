# Threads, Workqueues & Device Drivers

| Primitive | Header | Typical Use |
| --- | --- | --- |
| `K_THREAD_DEFINE` | `<zephyr/kernel.h>` | Static stack and thread creation |
| `k_work` / `k_work_submit` | `<zephyr/kernel.h>` | Defer ISR work to system workqueue |
| `k_msgq` / `k_sem` / `k_mutex` | `<zephyr/kernel.h>` | Thread-safe ISR-to-thread queues and locking |
| `LOG_MODULE_REGISTER` | `<zephyr/logging/log.h>` | Deferred non-blocking log subsystem |
| `DEVICE_DT_GET` | `<zephyr/device.h>` | Compile-time devicetree driver handle lookup |

Inspect driver declarations directly in the local Zephyr checkout with `rg gpio_pin_toggle_dt include/zephyr/drivers/gpio.h`.
