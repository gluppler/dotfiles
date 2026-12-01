/* A MOSFET's drain current in its regions, its loss as a switch, and CMOS switching power. */
#include <stdio.h>

static const char *REGIONS[] = {"off", "triode", "saturation"};

/* The square-law model. Returns the current and sets the region: 0 off, 1 triode, 2 saturation. */
static double drain_current(double k, double vth, double vgs, double vds, int *region)
{
    double vov = vgs - vth; /* the overdrive above threshold */
    if (vov <= 0) {
        *region = 0;
        return 0.0;
    }
    if (vds < vov) {
        *region = 1;
        return k * (vov * vds - 0.5 * vds * vds);
    }
    *region = 2;
    return 0.5 * k * vov * vov;
}

int main(void)
{
    double k = 2.0, vth = 1.5; /* A/V^2 and V */
    const double gates[] = {1.0, 2.5, 3.3}, drains[] = {0.2, 1.0, 3.0};
    for (int g = 0; g < 3; g++) {
        for (int d = 0; d < 3; d++) {
            int region;
            double i = drain_current(k, vth, gates[g], drains[d], &region);
            printf("v_GS %.1f V, v_DS %.1f V: %.3f A, %s\n", gates[g], drains[d], i, REGIONS[region]);
        }
        if (gates[g] > vth)
            printf("  near v_DS = 0 it is a resistor of 1 / (k (v_GS - V_th)) = %.3f ohm\n", 1 / (k * (gates[g] - vth)));
    }
    const double switches[][2] = {{2.0, 0.030}, {5.0, 0.030}, {10.0, 0.025}};
    for (int s = 0; s < 3; s++)
        printf("%.0f A through %.0f mohm: %.3f W\n", switches[s][0], switches[s][1] * 1e3,
               switches[s][0] * switches[s][0] * switches[s][1]);
    double alpha = 0.1, c = 1e-9;
    const double chips[][2] = {{3.3, 100e6}, {1.8, 100e6}, {1.8, 50e6}, {1.0, 1e9}};
    for (int s = 0; s < 4; s++)
        printf("CMOS, alpha %.1f, 1 nF switched, %.1f V at %.0f MHz: %.1f mW\n", alpha, chips[s][0], chips[s][1] / 1e6,
               alpha * c * chips[s][0] * chips[s][0] * chips[s][1] * 1e3);
    return 0;
}
