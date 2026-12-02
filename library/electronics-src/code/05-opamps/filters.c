/* An inverting low-pass filter with gain, and Sallen-Key second-order low-pass filters. */
#include <math.h>
#include <stdio.h>

static const double PI = 3.14159265358979323846;

/* Rounding can leave a remainder such as -2e-15 where the answer is zero; show it as zero. */
static double tidy(double x) { return fabs(x) < 1e-9 ? 0.0 : x; }

int main(void)
{
    double rin = 10e3, rf = 100e3, cf = 1.6e-9, fc = 1 / (2 * PI * rf * cf);
    printf("inverting low-pass, 100k over 10k with 1.6 nF: gain %.0f, f_c %.1f Hz\n", rf / rin, fc);
    const double near[] = {0.1, 1.0, 10.0};
    for (int k = 0; k < 3; k++) {
        double mag = rf / rin / sqrt(1 + near[k] * near[k]);
        printf("  %7.1f Hz: gain %6.3f, %6.2f dB\n", near[k] * fc, mag, 20 * log10(mag));
    }
    double r1 = 10e3, r2 = 10e3;
    const double caps[][2] = {{10e-9, 10e-9}, {20e-9, 10e-9}, {40e-9, 10e-9}};
    const double ratios[] = {0.5, 1.0, 2.0, 10.0};
    for (int k = 0; k < 3; k++) {
        double c1 = caps[k][0], c2 = caps[k][1], root = sqrt(r1 * r2 * c1 * c2);
        double q = root / (c2 * (r1 + r2));
        fc = 1 / (2 * PI * root);
        printf("Sallen-Key, 10k and 10k, C1 %.0f nF, C2 %.0f nF: f_c %.1f Hz, Q %.3f\n", c1 * 1e9, c2 * 1e9, fc, q);
        for (int j = 0; j < 4; j++) {
            double x = ratios[j], re = 1 - x * x, im = x / q; /* H = 1 / (1 - x^2 + j x / Q), x = f / f_c */
            printf("    at %4.1f f_c: %7.2f dB\n", x, tidy(-10 * log10(re * re + im * im)));
        }
    }
    return 0;
}
