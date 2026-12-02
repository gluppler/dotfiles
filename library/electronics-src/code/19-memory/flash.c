/* Flash keeps a bit as charge trapped above a transistor's channel, which shifts the threshold voltage at
   which the transistor turns on. Storing n bits in a cell needs 2^n threshold states in the same window, so the
   spacing between states shrinks as window / (2^n - 1); each extra bit needs more read references, slower and
   more careful programming, and tolerates fewer erase cycles. A drive's endurance, in terabytes written, is
   capacity x erase cycles / write amplification. Drives hide spare blocks: a "1 TB" drive built from 1024 GiB of
   flash keeps the difference for its own use. */
#include <stdio.h>

int main(void)
{
    static const char *names[] = {"SLC", "MLC", "TLC", "QLC"};
    static const int cycles[] = {100000, 10000, 3000, 1000};
    double window = 6.0, waf = 2.0, tbw, written, raw;
    int i, cap = 1000, daily = 50, sd = 32, card = 1000, days[] = {1, 10};
    printf("threshold window %.1f V\n", window);
    printf("cell  bits  states  read references  spacing mV  erase cycles\n");
    for (i = 0; i < 4; i++) {
        int states = 1 << (i + 1);
        printf("%-4s%6d%8d%17d%12.0f%14d\n", names[i], i + 1, states, states - 1, window / (states - 1) * 1000,
               cycles[i]);
    }
    printf("a %d GB drive, write amplification %.1f, %d GB written a day\n", cap, waf, daily);
    printf("cell  TB written  years  drive writes per day over 5 years\n");
    for (i = 0; i < 4; i++) {
        tbw = (double)cap * cycles[i] / waf / 1000;
        printf("%-4s%12.0f%7.1f%12.2f\n", names[i], tbw, tbw * 1000 / daily / 365, tbw / (cap / 1000.0 * 365 * 5));
    }
    waf = 10.0;
    written = sd * card / waf;
    printf("a %d GB TLC card, %d cycles, small random writes amplified %.0f times: %.0f GB in all\n", sd, card, waf,
           written);
    for (i = 0; i < 2; i++)
        printf("  %d GB a day: %.0f days, %.1f years\n", days[i], written / days[i], written / days[i] / 365);
    raw = 1024 * 1073741824.0 / 1e9;
    printf("1024 GiB of flash = %.1f GB; sold as 1000 GB, it keeps %.2f %% spare\n", raw, (raw - 1000) / 1000 * 100);
    return 0;
}
