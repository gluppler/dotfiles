/* How hot a chip runs. On a board in still air, T_J = T_A + theta_JA P, where theta_JA was measured on a
   standard test board and only approximates yours. Measured from the top of a running package,
   T_J = T_T + psi_JT P: psi_JT is small because most of the heat leaves through the board, not the top, so
   using theta_JC there overstates the junction temperature. With a heatsink the path is
   theta_JC + theta_CS + theta_SA. */
#include <stdio.h>

int main(void)
{
    const char *names[] = {"SOT-23-5", "SOIC-8", "TSSOP-20", "LQFP-64", "QFN-32, pad soldered, vias", "BGA-256"};
    const double thetas[] = {200.0, 120.0, 85.0, 50.0, 30.0, 22.0}, loads[] = {0.5, 1.5};
    const double ta = 50.0, tmax = 125.0;
    printf("junction temperature in 50 C air; limit 125 C\n");
    printf("  package                       theta_JA    0.5 W    1.5 W   most power\n");
    for (int i = 0; i < 6; i++) {
        printf("  %-28s%6.0f C/W", names[i], thetas[i]);
        for (int j = 0; j < 2; j++) {
            double tj = ta + thetas[i] * loads[j];
            if (tj <= tmax)
                printf(" %6.1f C", tj);
            else
                printf("  too hot");
        }
        printf(" %7.2f W\n", (tmax - ta) / thetas[i]);
    }
    double tt = 71.0, psi = 0.6, thetajc = 8.0, watts = 2.5;
    printf("top of a BGA at %.1f C losing %.1f W: junction %.1f C with psi_JT %.1f; wrongly %.1f C with theta_JC %.0f\n", tt,
           watts, tt + psi * watts, psi, tt + thetajc * watts, thetajc);
    double jc = 3.0, cs = 0.4, sa = 8.0, w = 6.0, air = 40.0;
    printf("6 W processor with a heatsink in 40 C air: %.1f C; with a fan making theta_SA 3 C/W: %.1f C\n",
           air + w * (jc + cs + sa), air + w * (jc + cs + 3.0));
    return 0;
}
