/* Where a return current flows, in a model of two paths through the ground plane: straight
   back across the plane, with less resistance but a large loop, or right under the track, a
   longer way round but the smallest loop. The current divides by the impedance of each,
   Z = R + j 2 pi f L, so resistance rules at low frequency and inductance at high. */
#include <math.h>
#include <stdio.h>

static const double PI = 3.14159265358979323846;

int main(void)
{
    double ra = 0.8e-3, la = 20e-9; /* straight across: ohms and henries */
    double rb = 2.0e-3, lb = 1e-9;  /* under the track */
    printf("     frequency  share under the track\n");
    const double freqs[] = {0.0, 1e3, 1e4, 3e4, 1e5, 1e6, 1e7, 1e8};
    for (int k = 0; k < 8; k++) {
        double w = 2 * PI * freqs[k];
        /* I_b / I = Z_a / (Z_a + Z_b), as magnitudes */
        double za = sqrt(ra * ra + (w * la) * (w * la));
        double total = sqrt((ra + rb) * (ra + rb) + (w * (la + lb)) * (w * (la + lb)));
        printf("%14.0f Hz  %5.1f%%\n", freqs[k], za / total * 100);
    }
    double crossover = sqrt((rb * rb - ra * ra) / (la * la - lb * lb)) / (2 * PI);
    printf("the two paths carry equal shares at %.2f kHz, where |Z_a| = |Z_b|\n", crossover / 1e3);
    printf("well above it the shares go as the inductances: %.1f%% under the track\n", la / (la + lb) * 100);
    return 0;
}
