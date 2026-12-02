/* RC low-pass and high-pass filters swept through the corner frequency, and decibels. */
#include <math.h>
#include <stdio.h>

static const double PI = 3.14159265358979323846;

int main(void)
{
    double r = 1.6e3, c = 100e-9, fc = 1 / (2 * PI * r * c);
    printf("1.6k and 100 nF: f_c = %.1f Hz\n", fc);
    const double freqs[] = {10.0, 100.0, fc, 10e3, 100e3};
    for (int k = 0; k < 5; k++) {
        double f = freqs[k], x = 2 * PI * f * r * c; /* omega R C, which is f / f_c */
        double low = 1 / sqrt(1 + x * x), high = x / sqrt(1 + x * x), angle = atan(x) * 180 / PI;
        printf("  %8.1f Hz: low-pass %8.3f dB at %6.1f deg, high-pass %8.3f dB at %5.1f deg\n", f, 20 * log10(low),
               -angle, 20 * log10(high), 90 - angle);
    }
    const double ratios[] = {2.0, 10.0, 0.5, 0.1, 1 / sqrt(2)};
    for (int k = 0; k < 5; k++)
        printf("ratio %.3f: %7.2f dB as voltages, %7.2f dB as powers\n", ratios[k], 20 * log10(ratios[k]),
               10 * log10(ratios[k]));
    return 0;
}
