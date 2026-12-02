/* A real capacitor: its capacitance C in series with an inductance ESL, from its terminations and
   mounting, and a resistance ESR, from its plates and the losses of its dielectric:
   Z = ESR + j (w ESL - 1 / (w C)). Below the self-resonant frequency f0 = 1 / (2 pi sqrt(ESL C)) it acts
   as a capacitor, at f0 only the ESR is left, and above it acts as an inductor. The dissipation factor
   tan d = w C ESR is the share of energy lost each cycle. */
#include <math.h>
#include <stdio.h>

int main(void)
{
    const double PI = 3.14159265358979323846;
    const char *names[] = {"10 nF with 1 nH", "100 nF X7R 0402", "1 uF X7R 0603", "10 uF X5R 0805",
                           "100 uF aluminium can", "100 uF polymer"};
    const double cs[] = {10e-9, 100e-9, 1e-6, 10e-6, 100e-6, 100e-6};
    const double esls[] = {1.0e-9, 0.4e-9, 0.6e-9, 0.8e-9, 4.0e-9, 2.0e-9};
    const double esrs[] = {0.050, 0.030, 0.010, 0.005, 0.150, 0.015};
    const double freqs[] = {1e4, 1e5, 1e6, 1e7, 1e8};
    printf("part                   f0 MHz      10 kHz     100 kHz       1 MHz      10 MHz     100 MHz\n");
    for (int i = 0; i < 6; i++) {
        double f0 = 1 / (2 * PI * sqrt(esls[i] * cs[i]));
        printf("%-20s %8.3f", names[i], f0 / 1e6);
        for (int k = 0; k < 5; k++) {
            double w = 2 * PI * freqs[k];
            double x = w * esls[i] - 1 / (w * cs[i]);
            printf(" %10.4f%c", hypot(esrs[i], x), x < 0 ? 'C' : 'L');
        }
        printf("\n");
    }
    printf("ohms; C: still capacitive, L: past resonance\n");
    printf("dissipation factor at 120 Hz and at 1 kHz, tan d = w C ESR:\n");
    for (int i = 4; i < 6; i++)
        printf("  %s: %.2f%% and %.2f%%\n", names[i], 2 * PI * 120 * cs[i] * esrs[i] * 100,
               2 * PI * 1e3 * cs[i] * esrs[i] * 100);
    return 0;
}
