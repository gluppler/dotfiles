/* A square wave rebuilt from its odd harmonics, and how a fast clock's harmonics fall off. */
#include <math.h>
#include <stdio.h>

static const double PI = 3.14159265358979323846;

/* 4/pi times the sum of sin(k w t) / k over the first `terms` odd k; t in periods. */
static double partial(double t, int terms)
{
    double total = 0.0;
    for (int n = 0; n < terms; n++) {
        int k = 2 * n + 1;
        total += sin(2 * PI * k * t) / k;
    }
    return 4 / PI * total;
}

int main(void)
{
    const int counts[] = {1, 3, 10, 50};
    for (int j = 0; j < 4; j++) {
        double peak = 0.0;
        for (int s = 1; s < 500; s++) { /* the high half of the period */
            double v = partial(s / 1000.0, counts[j]);
            peak = v > peak ? v : peak;
        }
        printf("%2d odd harmonics: %.4f mid-way along the high half, peak %.4f\n", counts[j], partial(0.25, counts[j]),
               peak);
    }
    printf("the peak settles near 1.18, not 1: the Gibbs overshoot never goes away\n");
    const int harmonics[] = {1, 3, 5, 7, 9, 21, 99};
    for (int j = 0; j < 7; j++) {
        int k = harmonics[j];
        printf("a 10 MHz clock's harmonic %2d, at %4d MHz: %6.1f dB\n", k, 10 * k, 20 * log10(1.0 / k));
    }
    return 0;
}
