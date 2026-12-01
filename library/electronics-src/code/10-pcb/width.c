/* Track width for a current by IPC-2221, I = k dT^0.44 A^0.725: the equation turned round for
   the cross-section, divided by the copper thickness; then the current each common width carries. */
#include <math.h>
#include <stdio.h>

/* mm of track for `current` amps at a rise of `rise` degrees. */
static double width(double current, double rise, double k, double ounces)
{
    double area = pow(current / (k * pow(rise, 0.44)), 1 / 0.725); /* square mils */
    return area / (1.378 * ounces) * 0.0254;                      /* 1 oz copper is 1.378 mil thick */
}

static double carries(double mm, double rise, double k, double ounces)
{
    double area = mm / 0.0254 * 1.378 * ounces;
    return k * pow(rise, 0.44) * pow(area, 0.725);
}

int main(void)
{
    printf("current  outer 10 C  outer 20 C  inner 10 C  outer 10 C, 2 oz\n");
    const double currents[] = {0.25, 0.5, 1.0, 2.0, 3.0, 5.0};
    for (int k = 0; k < 6; k++) {
        double i = currents[k];
        printf("%5.2f A  %7.2f mm  %7.2f mm  %7.2f mm  %9.2f mm\n", i, width(i, 10, 0.048, 1), width(i, 20, 0.048, 1),
               width(i, 10, 0.024, 1), width(i, 10, 0.048, 2));
    }
    const double widths[] = {0.15, 0.25, 0.5, 1.0, 2.0};
    for (int k = 0; k < 5; k++)
        printf("a %.2f mm outer track carries %.2f A for 10 C, %.2f A for 20 C\n", widths[k],
               carries(widths[k], 10, 0.048, 1), carries(widths[k], 20, 0.048, 1));
    printf("doubling the width multiplies the current by 2^0.725 = %.3f, not 2: a wide track cools less well for its "
           "size\n",
           pow(2, 0.725));
    return 0;
}
