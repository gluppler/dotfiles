/* A current-sense resistor: R = V_full / I_full, and the power it takes, I^2 R. The solder and copper
   at each end add resistance that only a four-terminal (Kelvin) connection leaves out; the element's
   tempco and the thermocouple voltage where it meets the copper set the rest of the error. */
#include <stdio.h>

int main(void)
{
    double full = 10.0, drop = 0.05; /* A at full scale, and the drop wanted then, V */
    double r = drop / full, p = full * full * r;
    printf("%.0f mV at %.0f A: R = %.1f mohm, taking %.2f W at full scale, %.0f%% of a 2 W part\n", drop * 1e3, full,
           r * 1e3, p, p / 2 * 100);
    double pad = 0.25e-3; /* ohm of solder and copper at each end, inside the current path */
    double two = r + 2 * pad;
    printf("measured at the current pads: %.2f mohm, %.1f%% high; at separate sense pads: %.2f mohm\n", two * 1e3,
           (two - r) / r * 100, r * 1e3);
    const int rises[] = {10, 40};
    const char *names[] = {"manganin element, 50 ppm/C", "copper track, 3930 ppm/C"};
    const double ppms[] = {50, 3930};
    for (int i = 0; i < 2; i++)
        for (int j = 0; j < 2; j++)
            printf("%d C warmer, %s: reads %.2f%% high\n", rises[i], names[j], ppms[j] * 1e-6 * rises[i] * 100);
    double emf = 1e-6 * 3; /* manganin against copper: about 1 uV per C, with the ends 3 C apart */
    const double currents[] = {10.0, 1.0, 0.1, 0.01};
    for (int i = 0; i < 4; i++) {
        double v = currents[i] * r;
        printf("%6.2f A: %8.1f uV across it, and 3 uV of thermocouple voltage is %.3f%% of that\n", currents[i],
               v * 1e6, emf / v * 100);
    }
    return 0;
}
