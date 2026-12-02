/* Reflection coefficient, VSWR, return loss and mismatch loss of a load. */
#include <complex.h>
#include <math.h>
#include <stdio.h>

static const double PI = 3.14159265358979323846;

/* What a load zl does to a wave arriving on a line of impedance z0. */
static double complex reflection(double complex zl, double z0, double *vswr, double *rl, double *ml)
{
    double complex gamma = (zl - z0) / (zl + z0);
    double mag = cabs(gamma);
    *vswr = (1 + mag) / (1 - mag);
    *rl = -20 * log10(mag);
    *ml = -10 * log10(1 - mag * mag);
    return gamma;
}

int main(void)
{
    const double complex loads[] = {75, 100, CMPLX(30, -40), CMPLX(50, 50)};

    for (int i = 0; i < 4; i++) {
        double complex zl = loads[i];
        double vswr, rl, ml;
        double complex gamma = reflection(zl, 50.0, &vswr, &rl, &ml);
        double angle = atan2(cimag(gamma) + 0.0, creal(gamma)) * 180 / PI;
        printf("ZL %.0f%c%.0fj ohm: |gamma| %.3f at %.1f deg, VSWR %.2f, return loss %.1f dB, "
               "mismatch loss %.2f dB\n", creal(zl), cimag(zl) < 0 ? '-' : '+', fabs(cimag(zl)),
               cabs(gamma), angle, vswr, rl, ml);
    }
    return 0;
}
