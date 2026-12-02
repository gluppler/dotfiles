/* How long is a rising edge, and how long can a trace be before it acts as a transmission line? */
#include <math.h>
#include <stdio.h>

static const double C0 = 299792458.0; /* speed of light in vacuum, m/s */

/* Delay per metre, spatial length of the rising edge, and the longest lumped trace. */
static void edge(double rise, double er_eff, double *delay, double *length, double *lumped)
{
    *delay = sqrt(er_eff) / C0;
    *length = rise / *delay;
    *lumped = *length / 6.0;
}

int main(void)
{
    const double rises[] = {1e-9, 0.5e-9, 0.1e-9};
    const char *names[] = {"outer", "inner"};
    const double er_eff[] = {3.0, 4.3};

    for (int i = 0; i < 3; i++) {
        double rise = rises[i];
        printf("rise time %.0f ps: knee %.2f GHz, bandwidth %.2f GHz\n",
               rise * 1e12, 0.5 / rise / 1e9, 0.35 / rise / 1e9);
        for (int k = 0; k < 2; k++) {
            double delay, length, lumped;
            edge(rise, er_eff[k], &delay, &length, &lumped);
            printf("  %s layer: %.2f ps/mm, edge %.1f mm, lumped below %.1f mm\n",
                   names[k], delay * 1e9, length * 1e3, lumped * 1e3);
        }
    }
    return 0;
}
