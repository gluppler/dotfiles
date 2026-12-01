/* Short pulses. The die and its package store heat, so a pulse too short to warm them through raises
   the junction far less than the same power held steady. Datasheets plot this as a transient thermal
   impedance and often give it as resistances and time constants: Z(t) = sum Ri (1 - exp(-t / taui)).
   A single pulse of power P lasting t raises the junction by P Z(t). For a train of such pulses at duty
   cycle D, a common approximation is Z = D thJC + (1 - D) Z(t). */
#include <math.h>
#include <stdio.h>

static const double rs[] = {0.15, 0.35, 0.50}, taus[] = {1e-4, 3e-3, 5e-2}; /* C/W and s, thJC = 1.0 C/W */

static double z(double t)
{
    double total = 0.0;
    for (int i = 0; i < 3; i++)
        total += rs[i] * (1 - exp(-t / taus[i]));
    return total;
}

int main(void)
{
    printf("transient thermal impedance, 1.0 C/W held steady:\n");
    const double ts[] = {1e-5, 1e-4, 1e-3, 1e-2, 1e-1, 1.0};
    for (int i = 0; i < 6; i++)
        printf("  %8.2f ms: %.4f C/W\n", ts[i] * 1e3, z(ts[i]));
    double tc = 75.0, tjmax = 175.0;
    printf("the largest single pulse with the case at 75 C:\n");
    for (int i = 1; i < 4; i++)
        printf("  %6.2f ms: %7.1f W\n", ts[i] * 1e3, (tjmax - tc) / z(ts[i]));
    printf("  held steady: %7.1f W\n", (tjmax - tc) / 1.0);
    printf("100 W pulses of 1 ms, case at 75 C:\n");
    const double ds[] = {0.0, 0.1, 0.5};
    for (int i = 0; i < 3; i++) {
        double zz = ds[i] * 1.0 + (1 - ds[i]) * z(1e-3);
        printf("  duty %.1f: rise %5.1f C, junction %5.1f C\n", ds[i], 100 * zz, tc + 100 * zz);
    }
    return 0;
}
