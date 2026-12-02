/* Charge, current and energy in a capacitor, parallel plates, and capacitors combined. */
#include <stdio.h>

static const double EPS0 = 8.854187817e-12; /* permittivity of free space, farads per metre */

/* C = eps0 eps_r A / d. */
static double plates(double eps_r, double area, double gap) { return EPS0 * eps_r * area / gap; }

/* In series capacitors combine like resistors in parallel. */
static double series(double a, double b) { return 1 / (1 / a + 1 / b); }

int main(void)
{
    double c = 100e-9, v = 5.0;
    printf("100 nF at %.0f V: q = %.3f uC, W = %.3f uJ\n", v, c * v * 1e6, 0.5 * c * v * v * 1e6);
    const char *rates[] = {"1 V/ms", "1 V/us", "1 V/ns"};
    const double slews[] = {1e3, 1e6, 1e9};
    for (int k = 0; k < 3; k++)
        printf("  changing at %s takes i = C dv/dt = %.1f mA\n", rates[k], c * slews[k] * 1e3);
    printf("a 1 F supercapacitor at 2.7 V holds %.3f J\n", 0.5 * 1.0 * 2.7 * 2.7);
    const char *names[] = {"1 cm^2 in air, 1 mm apart", "1 cm^2 pad over 1.6 mm FR-4", "100 cm^2 of planes 0.1 mm apart"};
    const double cases[][3] = {{1.0, 1e-4, 1e-3}, {4.5, 1e-4, 1.6e-3}, {4.3, 1e-2, 0.1e-3}};
    for (int k = 0; k < 3; k++)
        printf("%s: %.2f pF\n", names[k], plates(cases[k][0], cases[k][1], cases[k][2]) * 1e12);
    printf("10 uF in parallel with 100 nF: %.2f uF\n", (10e-6 + 100e-9) * 1e6);
    printf("1 uF in series with 1 uF: %.2f uF; 100 nF in series with 10 nF: %.2f nF\n", series(1e-6, 1e-6) * 1e6,
           series(100e-9, 10e-9) * 1e9);
    return 0;
}
