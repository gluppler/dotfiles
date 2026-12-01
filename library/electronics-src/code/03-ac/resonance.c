/* The resonant frequency, damping ratio and quality factor of a series RLC circuit. */
#include <math.h>
#include <stdio.h>

static const double PI = 3.14159265358979323846;

int main(void)
{
    double l = 10e-6, c = 100e-9, w0 = 1 / sqrt(l * c), f0 = w0 / (2 * PI);
    printf("10 uH and 100 nF: omega_0 %.0f rad/s, f_0 %.3f kHz, sqrt(L/C) %.2f ohm\n", w0, f0 / 1e3, sqrt(l / c));
    const double rs[] = {1.0, 5.0, 20.0, 50.0};
    for (int k = 0; k < 4; k++) {
        double zeta = rs[k] / 2 * sqrt(c / l), q = 1 / (2 * zeta);
        char kind[40];
        if (fabs(zeta - 1) < 1e-9)
            snprintf(kind, sizeof kind, "critically damped");
        else if (zeta < 1)
            snprintf(kind, sizeof kind, "rings at %.3f kHz", f0 * sqrt(1 - zeta * zeta) / 1e3);
        else
            snprintf(kind, sizeof kind, "overdamped");
        printf("  R %4.0f ohm: zeta %.3f, Q %6.2f, bandwidth %7.3f kHz, %s\n", rs[k], zeta, q, f0 / q / 1e3, kind);
    }
    return 0;
}
