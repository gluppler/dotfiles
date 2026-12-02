/* Impedance seen through a length of lossless line, stubs, and a quarter-wave transformer. */
#include <complex.h>
#include <math.h>
#include <stdio.h>

static const double PI = 3.14159265358979323846;

/* Looking into a line of impedance z0 and electrical length theta (radians) ending in zl. */
static double complex z_in(double complex zl, double z0, double theta)
{
    double t = tan(theta);
    return z0 * (zl + I * z0 * t) / (z0 + I * zl * t);
}

/* Round away the -0.0 that floating point leaves near zero. */
static double tidy(double x)
{
    return fabs(x) < 0.005 ? 0.0 : x;
}

static void show(const char *before, double complex z)
{
    double re = tidy(creal(z)), im = tidy(cimag(z));
    printf("%s%.1f%c%.1fj ohm\n", before, re, im < 0 ? '-' : '+', fabs(im));
}

int main(void)
{
    double z0 = 50.0;
    char words[64];

    printf("100 ohm load on a 50 ohm line, seen from the other end:\n");
    for (int eighths = 1; eighths <= 4; eighths++) {
        snprintf(words, sizeof words, "  %d/8 wavelength: ", eighths);
        show(words, z_in(100.0, z0, PI * eighths / 4));
    }
    show("short-circuited stub, 1/8 wavelength: ", I * z0 * tan(PI / 4));
    show("open-circuited stub, 1/8 wavelength: ", -I * z0 / tan(PI / 4));

    double z1 = sqrt(z0 * 100.0);
    printf("quarter-wave transformer from 100 ohm to 50 ohm: %.2f ohm\n", z1);
    for (int tenths = 6; tenths <= 14; tenths += 2) {
        double complex z = z_in(100.0, z1, PI / 2 * tenths / 10);
        printf("  at %.1f f0: |gamma| %.3f\n", tenths / 10.0, cabs((z - z0) / (z + z0)));
    }
    double gm = 0.1;
    double ratio = gm / sqrt(1 - gm * gm) * 2 * sqrt(z0 * 100.0) / fabs(100.0 - z0);
    printf("  bandwidth for |gamma| below %.1f: %.1f %%\n", gm, (2 - 4 / PI * acos(ratio)) * 100);
    return 0;
}
