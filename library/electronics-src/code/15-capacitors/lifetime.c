/* How long an electrolytic capacitor lasts. A wet aluminium part's life doubles for every 10 C
   cooler its core runs than its rating, L = L0 2^((T0 - T) / 10); a polymer part's grows tenfold for
   every 20 C. Ripple current heats the core by I^2 ESR times the can's thermal resistance. Leakage
   after a few minutes is specified as about 0.01 C V microamps, or 3 uA if that is more. */
#include <math.h>
#include <stdio.h>

int main(void)
{
    double L0 = 2000.0, T0 = 105.0; /* rated life in hours at the rated temperature, C */
    double year = 8766.0;           /* hours */
    printf("2000 h at 105 C, wet aluminium against polymer:\n");
    const double temps[] = {105.0, 85.0, 65.0, 45.0};
    for (int i = 0; i < 4; i++) {
        double wet = L0 * pow(2, (T0 - temps[i]) / 10), polymer = L0 * pow(10, (T0 - temps[i]) / 20);
        printf("  core at %5.1f C: wet %9.0f h (%5.1f years), polymer %10.0f h (%6.1f years)\n", temps[i], wet,
               wet / year, polymer, polymer / year);
    }
    double esr = 0.1, theta = 40.0, ambient = 65.0; /* ohm, C per W from core to air, C */
    const double currents[] = {0.5, 1.0, 1.5};
    for (int i = 0; i < 3; i++) {
        double rise = currents[i] * currents[i] * esr * theta;
        double life = L0 * pow(2, (T0 - ambient - rise) / 10);
        printf("%.1f A rms of ripple: core %5.2f C above %.0f C air, wet life %7.0f h (%.1f years)\n", currents[i],
               rise, ambient, life, life / year);
    }
    const double cs[] = {470.0, 100.0, 10.0}, vs[] = {25.0, 16.0, 16.0};
    for (int i = 0; i < 3; i++) {
        double leak = fmax(0.01 * cs[i] * vs[i], 3.0);
        printf("%5.0f uF %2.0f V: leakage up to %6.1f uA after a few minutes at rated voltage\n", cs[i], vs[i], leak);
    }
    return 0;
}
