/* Poles of first- and second-order systems, their step responses, and the same poles sampled. */
#include <math.h>
#include <stdio.h>

static const double PI = 3.14159265358979323846;

int main(void)
{
    double tau = 0.5, gain = 2.0;
    printf("first order, K = %.0f, tau = %.1f s: one pole, at s = %.1f\n", gain, tau, -1 / tau);
    const double times[] = {0.5, 1.0, 2.5};
    for (int j = 0; j < 3; j++)
        printf("  step response at %.1f s: %.4f\n", times[j], gain * (1 - exp(-times[j] / tau)));
    double w0 = 10.0, period = 0.01; /* rad/s, and a 10 ms sampling period for z = e^(sT) */
    const double zetas[] = {0.2, 0.7, 1.0, 2.0, -0.1};
    for (int j = 0; j < 5; j++) {
        double zeta = zetas[j], radius;
        printf("zeta %4.1f: ", zeta);
        if (zeta < 1) {
            double re = -zeta * w0, im = w0 * sqrt(1 - zeta * zeta);
            double overshoot = exp(-PI * zeta / sqrt(1 - zeta * zeta)) * 100;
            printf("s = %.3f +- %.3fj, overshoot %.1f%%", re, im, overshoot);
            radius = exp(re * period);
        } else {
            double root = w0 * sqrt(zeta * zeta - 1);
            double a = -zeta * w0 + root, b = -zeta * w0 - root;
            printf("s = %.3f and %.3f, no overshoot", a, b);
            radius = exp(a * period); /* the slower pole is the larger z */
        }
        printf("; |z| = %.4f, %s\n", radius, radius < 1 ? "stable" : "unstable");
    }
    return 0;
}
