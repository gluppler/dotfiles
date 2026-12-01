/* Choosing termination resistors, and what each one costs in current and power. */
#include <stdio.h>

/* Pull-up and pull-down whose parallel value is z0 and whose open voltage is vtt. */
static void thevenin(double vcc, double vtt, double z0, double *up, double *down)
{
    *up = z0 * vcc / vtt;
    *down = z0 * vcc / (vcc - vtt);
}

int main(void)
{
    double vcc = 3.3, z0 = 50.0, r_out = 15.0, delay = 2e-9, clock = 10e-9, up, down;

    printf("%.1f V driver with %.0f ohm output resistance, %.0f ohm line, %.0f ns long:\n",
           vcc, r_out, z0, delay * 1e9);
    printf("  series: %.0f ohm at the driver; no current once the line settles\n", z0 - r_out);
    printf("  end, to ground: %.1f mA and %.1f mW while high\n", vcc / z0 * 1e3, vcc * vcc / z0 * 1e3);
    thevenin(vcc, vcc / 2, z0, &up, &down);
    printf("  Thevenin to %.2f V: %.0f ohm up, %.0f ohm down; %.1f mW while driven, %.1f mA either way\n",
           vcc / 2, up, down, vcc * vcc / down * 1e3, vcc / 2 / z0 * 1e3);
    printf("  RC, DC-balanced data: %.0f ohm, %.1f mW; C at least %.1f nF (RC ten clock periods of %.0f ns)\n",
           z0, vcc * vcc / (4 * z0) * 1e3, 10 * clock / z0 * 1e9, clock * 1e9);
    printf("  round trip %.0f ns: ringing is likely without termination once that exceeds the rise time\n",
           2 * delay * 1e9);
    return 0;
}
