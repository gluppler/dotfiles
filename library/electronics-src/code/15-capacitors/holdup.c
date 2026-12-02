/* Capacitors that store energy. A reservoir after a full-wave rectifier sags between peaks by about
   dV = I / (2 f C). Falling from V1 to V2 a capacitor gives up C (V1^2 - V2^2) / 2, which carries a
   constant power P for t = C (V1^2 - V2^2) / (2 P), or a constant current I for t = C (V1 - V2) / I.
   A supercapacitor cell stands only about 2.7 V, so cells are stacked, and its ESR drops I ESR at once. */
#include <math.h>
#include <stdio.h>

int main(void)
{
    double f = 50.0, load = 1.0; /* mains frequency, Hz; load current, A */
    printf("reservoir after a full-wave rectifier, 1 A at 50 Hz:\n");
    const double cs[] = {2200e-6, 4700e-6, 10000e-6};
    for (int i = 0; i < 3; i++)
        printf("  %6.0f uF: ripple %.3f V peak to peak\n", cs[i] * 1e6, load / (2 * f * cs[i]));
    double power = 100.0, v1 = 400.0, v2 = 300.0, gap = 0.02; /* W, V, V, s */
    double need = 2 * power * gap / (v1 * v1 - v2 * v2);
    printf("to carry %.0f W through a %.0f ms gap, falling from %.0f to %.0f V: C >= %.1f uF\n", power, gap * 1000, v1, v2,
           need * 1e6);
    const double fracs[] = {0.5, 0.7};
    for (int i = 0; i < 2; i++)
        printf("discharged to %.0f%% of its voltage, a capacitor has given up %.0f%% of its energy\n", fracs[i] * 100,
               (1 - fracs[i] * fracs[i]) * 100);
    double c = 0.47, amps = 1e-6; /* F, A: a clock chip kept running */
    v1 = 3.3;
    v2 = 1.8;
    double t = c * (v1 - v2) / amps;
    printf("0.47 F from 3.3 to 1.8 V at 1 uA keeps a clock running %.1f hours (%.2f days)\n", t / 3600, t / 86400);
    double cell = 2.7, each = 10.0, esr = 0.02, rail = 5.0; /* V, F, Ohm, V */
    int cells = (int)ceil(rail / cell);
    printf("a %.1f V stack needs %d cells of %.1f V: %.1f F with %.0f mOhm\n", rail, cells, cell, each / cells,
           esr * cells * 1000);
    const double loads[] = {1.0, 10.0};
    for (int i = 0; i < 2; i++) {
        double drop = loads[i] * esr * cells;
        t = each / cells * (rail - drop - 3.0) / loads[i];
        printf("  %4.1f A: %.2f V lost at once, then %.2f s before the rail reaches 3.0 V\n", loads[i], drop, t);
    }
    return 0;
}
