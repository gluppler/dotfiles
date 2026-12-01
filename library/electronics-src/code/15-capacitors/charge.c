/* What a capacitor holds. Plates of area A a distance d apart, with a dielectric of relative
   permittivity er between them, make C = eps0 er A / d. The charge is Q = C V and the energy C V^2 / 2,
   and a current I = C dV/dt flows only while the voltage changes. In parallel capacitances add; in
   series their reciprocals add, and the smallest takes the largest share of the voltage. */
#include <stdio.h>

int main(void)
{
    double eps0 = 8.854e-12; /* F/m */
    const char *plates[] = {"1 cm2 in air, 1 mm apart", "1 cm2 of polypropylene film, 10 um thick",
                            "10 x 10 cm of board planes, 0.1 mm of FR-4"};
    const double ers[] = {1.0, 2.2, 4.3}, areas[] = {1.0, 1.0, 100.0}, gaps[] = {1.0, 0.01, 0.1};
    printf("parallel plates:\n");
    for (int i = 0; i < 3; i++) {
        double c = eps0 * ers[i] * areas[i] * 1e-4 / (gaps[i] * 1e-3); /* area in cm^2, gap in mm */
        printf("  %s: %.2f pF\n", plates[i], c * 1e12);
    }
    printf("charge and energy:\n");
    const char *names[] = {"100 uF", "10 uF", "4700 uF", "1 F"};
    const double cs[] = {100e-6, 10e-6, 4700e-6, 1.0}, vs[] = {12.0, 400.0, 50.0, 2.7};
    for (int i = 0; i < 4; i++)
        printf("  %-7s at %5.1f V: Q %8.1f mC, E %7.4f J\n", names[i], vs[i], cs[i] * vs[i] * 1e3,
               cs[i] * vs[i] * vs[i] / 2);
    printf("1 nF swung through 3.3 V in 2 ns draws %.2f A while it swings\n", 1e-9 * 3.3 / 2e-9);
    printf("1 mA into 1 uF ramps it at %.1f V/ms\n", 1e-3 / 1e-6 / 1000);
    double a = 10e-6, b = 22e-6;
    printf("10 uF and 22 uF: %.3f uF in parallel, %.3f uF in series\n", (a + b) * 1e6, a * b / (a + b) * 1e6);
    double total = 12.0;
    printf("in series across %.0f V the 10 uF takes %.3f V and the 22 uF %.3f V\n", total, total * b / (a + b),
           total * a / (a + b));
    return 0;
}
