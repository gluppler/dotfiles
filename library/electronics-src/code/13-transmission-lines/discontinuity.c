/* Small capacitors and inductors on a line: how big a dip, how much delay, and loaded impedance. */
#include <math.h>
#include <stdio.h>

/* A capacitor partway along a line: time constant of the dip (also the delay it adds) and the limit. */
static double shunt_c(double z0, double c, double rise, double *limit)
{
    *limit = 4e-12 * rise / 1e-9; /* C in pF below 4 x rise time in ns */
    return z0 * c / 2;
}

static double series_l(double z0, double l, double rise, double *limit)
{
    *limit = 10e-9 * rise / 1e-9; /* L in nH below 10 x rise time in ns */
    return l / (2 * z0);
}

/* Equal loads every 'spacing' metres lower the impedance and slow the line. */
static double loaded(double z0, double delay, double c_line, double c_load, double spacing, double *slower)
{
    double ratio = sqrt(1 + c_load / (c_line * spacing));
    *slower = delay * ratio;
    return z0 / ratio;
}

int main(void)
{
    double z0 = 50.0, rise = 0.5e-9, limit, slower;
    double tau = shunt_c(z0, 2e-12, rise, &limit);

    printf("2 pF partway along a %.0f ohm line, %.0f ps edge: tau %.0f ps, delay added %.0f ps, limit %.1f pF\n",
           z0, rise * 1e12, tau * 1e12, tau * 1e12, limit * 1e12);
    tau = series_l(z0, 3e-9, rise, &limit);
    printf("3 nH in series: tau %.0f ps, limit %.1f nH\n", tau * 1e12, limit * 1e9);
    double z = loaded(z0, 6.03e-9, 120e-12, 3e-12, 0.025, &slower);
    printf("3 pF every 25 mm on a line with 120 pF/m: Z0 falls to %.1f ohm, delay rises to %.2f ns/m\n",
           z, slower * 1e9);
    return 0;
}
