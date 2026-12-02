/* Electrostatic discharge. A charged person is modelled as a capacitor discharging through a resistor: the
   human body model used to rate chips is 100 pF and 1.5 kohm; the IEC 61000-4-2 test that products must pass is
   150 pF and 330 ohm, with a faster edge whose first peak the standard sets at 3.75 A per kV. A TVS diode across
   the line conducts above its breakdown voltage and holds the line near Vc = Vbr + I Rdyn, and a resistor between
   it and the chip limits the current into the pin's own small clamp diodes. The TVS's capacitance loads the signal:
   on a 50 ohm line it sees 25 ohm, source and load in parallel, and the edge rolls off at 1 / (2 pi 25 C). */
#include <stdio.h>

static const double PI = 3.14159265358979323846;

int main(void)
{
    static const int kvs[] = {2, 4, 8, 15}, rs[] = {22, 47, 100, 220};
    static const double cs[] = {0.2, 0.5, 1.0, 5.0, 30.0};
    double v, vbr = 6.0, rdyn = 0.4, i, vc;
    int k, j;
    printf("  kV   HBM peak A   HBM mJ   IEC V/R A   IEC first peak A   IEC mJ\n");
    for (k = 0; k < 4; k++) {
        v = kvs[k] * 1000.0;
        printf("%4d%13.3f%9.3f%12.2f%19.2f%9.3f\n", kvs[k], v / 1500, 0.5 * 100e-12 * v * v * 1000, v / 330,
               3.75 * kvs[k], 0.5 * 150e-12 * v * v * 1000);
    }
    printf("a TVS breaking down at %.1f V with %.1f ohm, before a 3.3 V chip whose pin clamps at 3.9 V\n", vbr, rdyn);
    printf("  kV   current A   clamp V   pin mA through 22, 47, 100 and 220 ohm\n");
    for (k = 0; k < 4; k++) {
        i = 3.75 * kvs[k];
        vc = vbr + i * rdyn;
        printf("%4d%12.2f%10.2f", kvs[k], i, vc);
        for (j = 0; j < 4; j++)
            printf("%8.0f", (vc - 3.9) / rs[j] * 1000);
        printf("\n");
    }
    printf("  series ohm   corner with a 5 pF pin, MHz\n");
    for (j = 0; j < 4; j++)
        printf("%12d%12.0f\n", rs[j], 1 / (2 * PI * rs[j] * 5e-12) / 1e6);
    printf("  TVS pF   corner on a 50 ohm line, MHz\n");
    for (j = 0; j < 5; j++)
        printf("%8.1f%10.0f\n", cs[j], 1 / (2 * PI * 25 * cs[j] * 1e-12) / 1e6);
    return 0;
}
