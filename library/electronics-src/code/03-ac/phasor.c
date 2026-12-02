/* Euler's formula summed from its series, and the impedance of R, L and C in series. */
#include <math.h>
#include <stdio.h>

static const double PI = 3.14159265358979323846;

/* e^(j theta) as 1 + j theta + (j theta)^2 / 2! + ...; each term is the last times j theta / k. */
static void euler(double theta, int terms, double *sum_re, double *sum_im)
{
    double re = 1.0, im = 0.0;
    *sum_re = 1.0;
    *sum_im = 0.0;
    for (int k = 1; k < terms; k++) {
        double next_re = -im * theta / k, next_im = re * theta / k;
        re = next_re;
        im = next_im;
        *sum_re += re;
        *sum_im += im;
    }
}

int main(void)
{
    const double thetas[] = {PI / 3, 1.0, 2.5};
    for (int k = 0; k < 3; k++) {
        double re, im, theta = thetas[k];
        euler(theta, 20, &re, &im);
        printf("theta %.4f: series %.6f + %.6fj, cos + j sin %.6f + %.6fj\n", theta, re, im, cos(theta), sin(theta));
    }
    double r = 100.0, l = 10e-6, c = 100e-9;
    printf("100 ohm, 10 uH and 100 nF in series:\n");
    const double freqs[] = {1e3, 50e3, 500e3, 10e6};
    for (int k = 0; k < 4; k++) {
        double w = 2 * PI * freqs[k], x_l = w * l, x_c = 1 / (w * c);
        double x = x_l - x_c; /* Z = R + j (omega L - 1 / (omega C)) */
        printf("  %8.0f kHz: X_L %9.2f, X_C %9.2f, |Z| %9.2f ohm at %6.1f deg\n", freqs[k] / 1e3, x_l, x_c, hypot(r, x),
               atan2(x, r) * 180 / PI);
    }
    return 0;
}
