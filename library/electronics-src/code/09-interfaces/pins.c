/* An LED's series resistor from a pin, rounded up to a standard value; and pull-up resistors:
   the smallest a pin can pull low, the rise time on a bus, and the current drawn while low. */
#include <stdio.h>

static const int E12[12] = {10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82};

/* The smallest E12 value, from 10 ohms up, that is at least `ohms`. */
static int e12_up(double ohms)
{
    for (int decade = 1;; decade *= 10)
        for (int k = 0; k < 12; k++)
            if (E12[k] * decade >= ohms)
                return E12[k] * decade;
}

int main(void)
{
    const struct { double supply; const char *colour; double vf; int ma; } leds[] = {
        {3.3, "red", 2.0, 5}, {3.3, "yellow", 2.1, 5}, {5.0, "red", 2.0, 10}, {5.0, "white", 3.0, 5}, {3.3, "blue", 3.0, 1},
    };
    for (int k = 0; k < 5; k++) {
        double r = (leds[k].supply - leds[k].vf) / (leds[k].ma / 1000.0);
        int fit = e12_up(r);
        double current = (leds[k].supply - leds[k].vf) / fit;
        printf("%.1f V, %-6s LED at %.1f V, %2d mA: R = %5.0f ohms, fit %3d: %.2f mA, %.1f mW in the resistor\n",
               leds[k].supply, leds[k].colour, leds[k].vf, leds[k].ma, r, fit, current * 1000,
               current * current * fit * 1000);
    }
    double vdd = 3.3, vol = 0.4, iol = 0.003, c = 50e-12; /* a pin that sinks 3 mA at 0.4 V, and 50 pF of wiring */
    printf("pull-up on %.1f V: at least (V_DD - V_OL) / I_OL = %.0f ohms\n", vdd, (vdd - vol) / iol);
    const int values[] = {1000, 2200, 4700, 10000, 47000};
    for (int k = 0; k < 5; k++)
        printf("  %5d ohms: rise time 2.2 R C = %6.0f ns, %.3f mA while held low\n", values[k],
               2.2 * values[k] * c * 1e9, vdd / values[k] * 1000);
    return 0;
}
