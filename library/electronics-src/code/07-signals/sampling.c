/* Aliasing: where frequencies above half the sampling rate land, and samples that cannot
   tell two sines apart. */
#include <math.h>
#include <stdio.h>

static const double PI = 3.14159265358979323846;

/* Rounding can leave a remainder such as -5e-16 where the answer is zero; show it as zero. */
static double tidy(double x) { return fabs(x) < 1e-9 ? 0.0 : x; }

/* |f - k f_s| for the nearest whole k: the frequency the samples show. */
static double alias(double f, double fs)
{
    double k = floor(f / fs + 0.5);
    return fabs(f - k * fs);
}

int main(void)
{
    double fs = 10e3;
    const double freqs[] = {1e3, 4e3, 6e3, 9e3, 11e3, 21e3, 49e3};
    for (int j = 0; j < 7; j++)
        printf("%2.0f kHz sampled at %.0f kHz looks like %.0f kHz\n", freqs[j] / 1e3, fs / 1e3,
               alias(freqs[j], fs) / 1e3);
    for (int n = 0; n < 6; n++) {
        double a = sin(2 * PI * 1e3 * n / fs), b = sin(2 * PI * 11e3 * n / fs);
        printf("sample %d: 1 kHz gives %7.4f, 11 kHz gives %7.4f\n", n, tidy(a), tidy(b));
    }
    printf("to keep audio up to 20 kHz, sample faster than %.0f kHz; CDs use 44.1 kHz\n", 2 * 20e3 / 1e3);
    return 0;
}
