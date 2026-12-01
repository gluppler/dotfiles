/* Switch and relay contacts. A contact's resistance, tens of milliohms, warms it as I^2 R, and grows as the
   contact wears. Opening a contact on an inductive load draws an arc, because the coil drives its current on
   across the gap. A capacitor across the contact takes the current instead; to hold the voltage below V it must
   store the coil's energy, C >= L I^2 / V^2. A resistor in series with it limits the current when the contact
   next closes on the charged capacitor, R >= Vsupply / Iclose, but makes a step of I R when the contact opens, so
   R <= V / I. Lamps and motors draw several times their running current when switched on, so a contact's rating
   must cover the surge. */
#include <stdio.h>

int main(void)
{
    static const double currents[] = {0.1, 1.0, 5.0, 10.0};
    static const char *loads[] = {"solenoid valve", "contactor coil", "motor brake"};
    static const double vs[] = {24.0, 24.0, 48.0}, is[] = {0.5, 0.2, 1.0}, mhs[] = {50.0, 300.0, 100.0};
    static const char *surges[] = {"heater", "motor", "tungsten lamp"};
    static const int ks[] = {1, 6, 10};
    double i, vmax = 300.0, c, surge;
    int k;
    printf("  current A   30 mohm, mW   100 mohm when worn, mW\n");
    for (k = 0; k < 4; k++) {
        i = currents[k];
        printf("%11.1f%14.1f%24.1f\n", i, i * i * 0.03 * 1000, i * i * 0.1 * 1000);
    }
    printf("an RC across the contact, keeping it below %.0f V and the closing current below 1 A\n", vmax);
    printf("  load                  V     A   L mH   C at least uF   R from   R to, ohm\n");
    for (k = 0; k < 3; k++) {
        c = mhs[k] / 1000 * is[k] * is[k] / (vmax * vmax);
        printf("  %-18s%4.0f%6.1f%7.0f%16.3f%9.0f%11.0f\n", loads[k], vs[k], is[k], mhs[k], c * 1e6, vs[k] / 1.0,
               vmax / is[k]);
    }
    printf("  load, 2 A running   surge   surge A   on a 10 A resistive contact\n");
    for (k = 0; k < 3; k++) {
        surge = 2.0 * ks[k];
        printf("  %-20s%4dx%10.0f   %s\n", surges[k], ks[k], surge, surge <= 10 ? "within rating" : "beyond rating");
    }
    return 0;
}
