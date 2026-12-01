/* A DRAM cell is a capacitor Cs behind one transistor. Reading joins it to a bit line of capacitance Cb that was
   precharged to VDD/2, and the charge shares: the bit line moves by (V_cell - VDD/2) Cs / (Cs + Cb), about a tenth
   of a volt, which a sense amplifier detects and then drives to the full level, writing the cell back. Leakage
   drains a stored 1, so every row must be refreshed before its signal falls below what the sense amplifier can
   trust. A DDR4 chip refreshes all its rows with 8192 commands every 64 ms, one each tREFI, and each takes tRFC,
   during which the chip can do nothing else; above 85 C leakage is faster and the rate doubles. */
#include <stdio.h>

int main(void)
{
    static const int ratios[] = {2, 4, 6, 10}, leaks[] = {1, 10, 50, 150};
    static const char *names[] = {"DDR4 4 Gb", "DDR4 8 Gb", "DDR4 16 Gb", "DDR5 16 Gb", "DDR5 32 Gb"};
    static const int windows[] = {64, 64, 64, 32, 32}, trfcs[] = {260, 350, 550, 295, 410};
    double vdd = 1.2, cs = 25.0, need = 0.040, vmin, q, base;
    int i, ratio = 4;
    printf("cell %.0f fF, VDD %.1f V, bit line precharged to %.1f V\n", cs, vdd, vdd / 2);
    printf("  bit line / cell   signal for a 1, mV\n");
    for (i = 0; i < 4; i++)
        printf("%9d%18.1f\n", ratios[i], (vdd - vdd / 2) / (1 + ratios[i]) * 1000);
    vmin = vdd / 2 + need * (1 + ratio);
    q = cs * (vdd - vmin);
    printf("a sense amplifier needing %.0f mV with a %d:1 bit line accepts a cell down to %.2f V: %.1f fC may leak\n",
           need * 1000, ratio, vmin, q);
    printf("  leakage fA   retention ms\n");
    for (i = 0; i < 4; i++)
        printf("%10d%15.1f\n", leaks[i], q / leaks[i] * 1000);
    base = q / 150 * 1000;
    printf("the 150 fA cell, leakage doubling each 10 C: %.1f ms at 75 C, %.1f ms at 85 C, %.1f ms at 95 C\n",
           base * 2.0, base, base / 2.0);
    printf("refresh: 8192 commands per window; a 65536-row bank refreshes 8 rows each time\n");
    printf("  chip          window ms  tREFI ns  tRFC ns  busy %%  busy above 85 C, %%\n");
    for (i = 0; i < 5; i++) {
        double trefi = windows[i] * 1e6 / 8192;
        printf("  %-12s%10d%10.3f%9d%8.2f%12.2f\n", names[i], windows[i], trefi, trfcs[i], trfcs[i] / trefi * 100,
               trfcs[i] / (trefi / 2) * 100);
    }
    return 0;
}
