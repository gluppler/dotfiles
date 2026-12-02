/* Series and parallel resistors, and voltage and current dividers, with and without a load. */
#include <stdio.h>

static double series(const double *rs, int n)
{
    double total = 0.0;
    for (int k = 0; k < n; k++)
        total += rs[k];
    return total;
}

/* In parallel the conductances add. */
static double parallel(const double *rs, int n)
{
    double g = 0.0;
    for (int k = 0; k < n; k++)
        g += 1 / rs[k];
    return 1 / g;
}

/* V_out = V_in R2 / (R1 + R2), with nothing drawing current from the output. */
static double divider(double vin, double r1, double r2) { return vin * r2 / (r1 + r2); }

int main(void)
{
    const double rs[] = {1000.0, 2200.0, 4700.0}, a[] = {10e3, 1e3}, b[] = {10e3, 10e3};
    printf("1k, 2.2k and 4.7k: %.0f ohm in series, %.1f ohm in parallel\n", series(rs, 3), parallel(rs, 3));
    printf("10k in parallel with 1k: %.1f ohm; two 10k: %.1f ohm\n", parallel(a, 2), parallel(b, 2));
    printf("5 V on 10k over 4.7k: %.3f V\n", divider(5.0, 10e3, 4.7e3));
    const double loads[] = {0.0, 1e6, 220e3, 100e3};
    for (int k = 0; k < 4; k++) {
        /* A load sits in parallel with the lower resistor. */
        double pair[] = {100e3, loads[k]};
        double bottom = loads[k] == 0 ? 100e3 : parallel(pair, 2);
        char name[32];
        if (loads[k] == 0)
            snprintf(name, sizeof name, "no load");
        else
            snprintf(name, sizeof name, "a %.0fk load", loads[k] / 1e3);
        printf("4.2 V on 100k over 100k with %s: %.3f V\n", name, divider(4.2, 100e3, bottom));
    }
    double i = 3e-3, r1 = 1e3, r2 = 2e3;
    printf("%.0f mA into 1k and 2k in parallel: %.3f mA through 1k, %.3f mA through 2k\n", i * 1e3,
           i * r2 / (r1 + r2) * 1e3, i * r1 / (r1 + r2) * 1e3);
    return 0;
}
