/* A MOSFET's on-resistance rises with temperature, here by 0.6 % per C, so its loss heats it, which
   raises the loss: TJ = TA + thJA I^2 R25 (1 + a (TJ - 25)). Solved for TJ, this settles if
   thJA I^2 R25 a < 1 and runs away otherwise. An inductive load switched off with nothing to clamp it
   drives the MOSFET into avalanche, which it survives only up to its rated energy:
   E = L I^2 / 2 x VBR / (VBR - VDD), more than the energy the inductor held. */
#include <stdio.h>

int main(void)
{
    double ta = 50.0, amps = 10.0, a = 0.006;
    printf("10 A held on in 50 C air:\n");
    const char *names[] = {"4 mOhm, 40 C/W ", "10 mOhm, 40 C/W", "20 mOhm, 40 C/W", "25 mOhm, 70 C/W"};
    const double r25s[] = {0.004, 0.010, 0.020, 0.025}, jas[] = {40.0, 40.0, 40.0, 70.0};
    for (int i = 0; i < 4; i++) {
        double k = jas[i] * amps * amps * r25s[i];
        double den = 1 - k * a;
        if (den <= 0) {
            printf("  %s: runs away; every degree adds more than a degree\n", names[i]);
            continue;
        }
        double tj = (ta + k * (1 - 25 * a)) / den;
        double r = r25s[i] * (1 + a * (tj - 25));
        printf("  %s: junction %6.1f C, R %5.2f mOhm, %5.2f W%s\n", names[i], tj, r * 1000, amps * amps * r,
               tj > 150 ? ", over the 150 C limit" : "");
    }
    double ell = 1e-3, i = 5.0, vbr = 60.0, vdd = 24.0;
    double stored = ell * i * i / 2;
    printf("1 mH carrying 5 A, switched off from 24 V with no clamp, VBR 60 V: the inductor held %.1f mJ, the MOSFET "
           "takes %.1f mJ\n", stored * 1000, stored * vbr / (vbr - vdd) * 1000);
    return 0;
}
