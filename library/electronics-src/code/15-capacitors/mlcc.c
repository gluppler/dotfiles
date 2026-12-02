/* How a capacitor's build sets its value. An MLCC with n electrodes is n - 1 thin capacitors in
   parallel, C = eps0 er A (n - 1) / d. Three parts worked out from their layer thickness and
   dielectric constant, with the field each layer sees at rated voltage. Then aluminium oxide, grown
   about 1.4 nm thick for every volt it is formed at, on foil etched to many times its flat area. */
#include <math.h>
#include <stdio.h>

int main(void)
{
    double eps0 = 8.854e-12; /* F/m */
    const char *names[] = {"100 pF C0G 0402", "100 nF X7R 0402", "10 uF X5R 0603"};
    const double targets[] = {100e-12, 100e-9, 10e-6}, ds[] = {10.0, 3.0, 1.0}, areas[] = {0.18, 0.18, 0.72};
    const double metals[] = {1.0, 1.0, 0.7}, volts[] = {50, 16, 6.3};
    const int ers[] = {30, 2500, 3500};
    printf("part                  er    d um  layers  stack mm  field at rating\n");
    for (int i = 0; i < 3; i++) {
        double layer = eps0 * ers[i] * areas[i] * 1e-6 / (ds[i] * 1e-6); /* one dielectric layer */
        int gaps = (int)ceil(targets[i] / layer);
        double stack = gaps * (ds[i] + metals[i]) / 1000;
        printf("%-20s %5d  %5.1f  %6d  %8.3f  %5.2f V/um\n", names[i], ers[i], ds[i], gaps, stack, volts[i] / ds[i]);
    }
    double er = 9.8, nm = 1.4; /* aluminium oxide: dielectric constant, and thickness per formation volt */
    printf("aluminium electrolytic foil, oxide formed at V_f:\n");
    const int formed[] = {10, 35, 100, 450}, gains[] = {100, 80, 40, 20};
    for (int i = 0; i < 4; i++) {
        double d = formed[i] * nm * 1e-9;
        double flat = eps0 * er * 1e-4 / d; /* F per cm^2 of flat foil */
        printf("  V_f %3d V: oxide %5.1f nm, %7.2f nF/cm2 flat, %6.3f uF/cm2 etched to %dx the area\n", formed[i],
               d * 1e9, flat * 1e9, flat * gains[i] * 1e6, gains[i]);
    }
    return 0;
}
