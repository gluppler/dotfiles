# Devicetree Aliases & GPIO Loop

This application needs a board devicetree with a usable `led0` alias. Check the board's wiring and LED polarity before building or flashing it.

```c
#include <errno.h>
#include <zephyr/kernel.h>
#include <zephyr/drivers/gpio.h>

static const struct gpio_dt_spec led =
    GPIO_DT_SPEC_GET(DT_ALIAS(led0), gpios);

int main(void)
{
    if (!gpio_is_ready_dt(&led))
        return -ENODEV;
    int rc = gpio_pin_configure_dt(&led, GPIO_OUTPUT_INACTIVE);
    if (rc < 0)
        return rc;
    for (;;) {
        rc = gpio_pin_toggle_dt(&led);
        if (rc < 0)
            return rc;
        k_msleep(500);
    }
}
```

`GPIO_DT_SPEC_GET` gets the controller, pin, and flags from devicetree. `gpio_is_ready_dt` checks the controller. `k_msleep` yields the thread while it waits; a busy loop wastes CPU time. See also [Embedded Systems Reference](../embedded-reference/index.html).
