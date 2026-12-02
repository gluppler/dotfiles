/* Schmitt trigger thresholds, and a noisy signal through a plain comparator and a Schmitt trigger. */
#include <stdint.h>
#include <stdio.h>

int main(void)
{
    double r1 = 10e3, r2 = 100e3, vsat = 12.0, vt = r1 / r2 * vsat;
    printf("R1 10k, R2 100k, output +-%.0f V: thresholds +-%.2f V, hysteresis %.2f V\n", vsat, vt, 2 * vt);

    uint64_t seed = 1;
    double plain = -vsat, schmitt = -vsat;
    int plain_switches = 0, schmitt_switches = 0, when[16];
    for (int k = 0; k < 800; k++) {
        /* Two periods of a triangle from -2 V to +2 V ... */
        int phase = k % 400;
        double v = phase < 200 ? -2.0 + phase * 0.02 : 6.0 - phase * 0.02;
        /* ... plus repeatable noise of up to 0.5 V each way, from a linear congruential generator. */
        seed = (seed * 1103515245u + 12345u) % 2147483648u;
        v += ((double)seed / 2147483648.0 - 0.5) * 1.0;
        double level = v > 0 ? vsat : -vsat;
        if (level != plain) {
            plain = level;
            plain_switches++;
        }
        if ((schmitt < 0 && v > vt) || (schmitt > 0 && v < -vt)) {
            schmitt = -schmitt;
            if (schmitt_switches < 16)
                when[schmitt_switches] = k;
            schmitt_switches++;
        }
    }
    printf("plain comparator: %d switches\n", plain_switches);
    printf("Schmitt trigger: %d switches, at samples ", schmitt_switches);
    for (int k = 0; k < schmitt_switches && k < 16; k++)
        printf(k ? ", %d" : "%d", when[k]);
    printf("\n");
    return 0;
}
