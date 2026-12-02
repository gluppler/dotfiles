/* Real capacitors: impedance against frequency with ESR and ESL, the self-resonant frequency,
   and the load capacitors a crystal needs. */
#include <math.h>
#include <stdio.h>

static const double PI = 3.14159265358979323846;
static const int E12[12] = {10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82}; /* tenths of a pF, and ten times those */

int main(void)
{
    const char *names[] = {"100 nF", "10 uF"};
    const double caps[] = {100e-9, 10e-6}, esls[] = {1e-9, 2e-9}, esrs[] = {0.02, 0.005};
    for (int p = 0; p < 2; p++) {
        double c = caps[p], esl = esls[p], esr = esrs[p];
        double f0 = 1 / (2 * PI * sqrt(esl * c));
        printf("%s: ESL %.0f nH, ESR %.0f mohm, self-resonant at %.3f MHz\n", names[p], esl * 1e9, esr * 1000, f0 / 1e6);
        const double freqs[] = {1e5, 1e6, f0, 1e8, 1e9};
        for (int k = 0; k < 5; k++) {
            double w = 2 * PI * freqs[k];
            double x = w * esl - 1 / (w * c); /* the reactance: negative is a capacitor, positive an inductor */
            double z = sqrt(esr * esr + x * x);
            printf("  %9.3f MHz: |Z| = %9.4f ohm, %s\n", freqs[k] / 1e6, z,
                   fabs(x) < 1e-9 ? "only the ESR left" : x < 0 ? "still a capacitor" : "now an inductor");
        }
    }
    const double crystals[4][2] = {{12.5, 4.0}, {8.0, 4.0}, {6.0, 3.0}, {18.0, 4.0}};
    for (int k = 0; k < 4; k++) {
        double cl = crystals[k][0], stray = crystals[k][1], want = 2 * (cl - stray);
        int best = 0;
        for (int decade = 1; decade <= 10; decade *= 10)
            for (int e = 0; e < 12; e++)
                if (best == 0 || fabs(E12[e] * decade - want * 10) < fabs(best - want * 10))
                    best = E12[e] * decade;
        printf("crystal C_L %4.1f pF, %.0f pF stray: C1 = C2 = 2 (C_L - C_stray) = %4.1f pF, fit %4.1f pF, giving %5.2f "
               "pF\n",
               cl, stray, want, best / 10.0, best / 10.0 / 2 + stray);
    }
    return 0;
}
