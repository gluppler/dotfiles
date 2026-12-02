/* A touch pad charged through 1 Mohm: the time to reach the input threshold, t = R C ln(V / (V
   - V_th)), counted by a 40 MHz clock, for the pad alone and with fingers of different sizes;
   and how a higher threshold widens the gap. */
#include <math.h>
#include <stdio.h>

int main(void)
{
    double r = 1e6, period = 25e-9; /* ohms, and the clock */
    double pad = 10e-12;            /* farads, the pad alone */
    const double thresholds[] = {0.5, 0.7};
    const char *words[] = {"half the supply", "a Schmitt input's 0.7 of the supply"};
    const double fingers[] = {0.0, 2e-12, 5e-12, 10e-12};
    for (int j = 0; j < 2; j++) {
        double threshold = thresholds[j];
        printf("threshold %s: ln(1 / (1 - %.1f)) = %.4f\n", words[j], threshold, log(1 / (1 - threshold)));
        int alone = (int)(r * pad * log(1 / (1 - threshold)) / period);
        for (int k = 0; k < 4; k++) {
            double t = r * (pad + fingers[k]) * log(1 / (1 - threshold));
            int counts = (int)(t / period); /* whole clock periods before the input reads high */
            printf("  %2.0f pF: %6.3f us, %3d counts, %3d more than alone\n", (pad + fingers[k]) * 1e12, t * 1e6, counts,
                   counts - alone);
        }
    }
    return 0;
}
