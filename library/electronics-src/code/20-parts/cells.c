/* Batteries. A cell's capacity in ampere-hours times its average voltage is its energy. At high current a cell
   delivers less: Peukert's law models this as t = H (C / (I H))^k, where the capacity C is rated over H hours and
   k is a little above 1 for lithium cells and well above 1 for lead-acid. Every cell has an internal resistance,
   so a load pulse drops its terminal voltage by I R; a coin cell of 10 to 30 ohm sags under a radio's 15 mA burst,
   and a capacitor beside it, C = I t / dV, supplies the burst instead. */
#include <math.h>
#include <stdio.h>

int main(void)
{
    static const char *names[] = {"CR2032 lithium coin", "AA alkaline", "AA NiMH", "18650 Li-ion", "18650 LiFePO4",
                                  "12 V lead-acid"};
    static const double vs[] = {3.0, 1.5, 1.2, 3.6, 3.2, 12.0}, cuts[] = {2.0, 0.9, 1.0, 2.5, 2.5, 10.5};
    static const double gs[] = {3.0, 23.0, 26.0, 47.0, 41.0, 2100.0};
    static const int mahs[] = {225, 2500, 2000, 3000, 1500, 7000}, rs[] = {10, 20, 30};
    static const char *packs[] = {"12 V 7 Ah lead-acid, rated over 20 h, k 1.25", "3 Ah Li-ion, rated over 5 h, k 1.05"};
    static const double caps[] = {7.0, 3.0}, hours[] = {20.0, 5.0}, ks[] = {1.25, 1.05};
    static const double loads[2][4] = {{0.35, 1.0, 3.5, 7.0}, {0.6, 1.5, 3.0, 6.0}};
    double wh, t, amps, sag;
    int i, j;
    printf("  cell                   V   cutoff V    mAh       Wh   mass g   Wh/kg\n");
    for (i = 0; i < 6; i++) {
        wh = vs[i] * mahs[i] / 1000;
        printf("  %-20s%5.1f%11.1f%7d%9.3f%9.0f%8.1f\n", names[i], vs[i], cuts[i], mahs[i], wh, gs[i],
               wh / (gs[i] / 1000));
    }
    printf("Peukert: running time and capacity actually delivered\n");
    for (i = 0; i < 2; i++) {
        printf("  %s\n", packs[i]);
        printf("    load A   hours   naive hours   Ah delivered\n");
        for (j = 0; j < 4; j++) {
            amps = loads[i][j];
            t = hours[i] * pow(caps[i] / (amps * hours[i]), ks[i]);
            printf("%10.2f%8.2f%14.2f%15.2f\n", amps, t, caps[i] / amps, amps * t);
        }
    }
    printf("a CR2032 under a 15 mA radio burst\n");
    printf("  internal ohm   sag V   fresh, at 3.0 V   half used, at 2.8 V\n");
    for (i = 0; i < 3; i++) {
        sag = 0.015 * rs[i];
        printf("%14d%8.2f%18.2f%22.2f\n", rs[i], sag, 3.0 - sag, 2.8 - sag);
    }
    printf("a capacitor carrying the 15 mA burst for 2 ms with 0.3 V sag: %.0f uF\n", 0.015 * 0.002 / 0.3 * 1e6);
    return 0;
}
