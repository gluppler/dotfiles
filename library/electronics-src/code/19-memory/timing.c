/* DRAM speeds in cycles and in time. A DDR bus moves two transfers per clock, so the clock is half the transfer
   rate and CAS latency CL cycles take CL x 2000 / rate nanoseconds; peak bandwidth is rate x bus width / 8.
   Each generation doubled the rate while the latency in nanoseconds stayed near 14 ns. A read finds its row
   already open (a hit: CL plus the burst), the bank idle (tRCD + CL + burst) or another row open (tRP + tRCD +
   CL + burst). Random lines from one bank come no faster than one per row cycle, tRC. */
#include <stdio.h>

int main(void)
{
    static const char *ddr[] = {"DDR-400", "DDR2-800", "DDR3-1600", "DDR4-2400", "DDR4-3200", "DDR5-4800", "DDR5-6400"};
    static const int rates[] = {400, 800, 1600, 2400, 3200, 4800, 6400}, cls[] = {3, 5, 11, 17, 22, 40, 52};
    static const char *other[] = {"LPDDR4X", "LPDDR5", "GDDR6", "HBM2E", "HBM3"};
    static const char *what[] = {"phone, 4 channels", "phone, 4 channels", "graphics card, 8 chips",
                                 "accelerator, 4 stacks", "accelerator, 5 stacks"};
    static const double gbps[] = {4.266, 6.4, 16.0, 3.2, 6.4};
    static const int pins[] = {16, 16, 32, 1024, 1024}, count[] = {4, 4, 8, 4, 5};
    int i, cl = 22, trcd = 22, trp = 22, burst = 4;
    double tck = 2000.0 / 3200, trc;
    printf("part          clock MHz  CL  latency ns  bus bits  peak GB/s\n");
    for (i = 0; i < 7; i++)
        printf("%-12s%10d%5d%11.2f%10d%11.1f\n", ddr[i], rates[i] / 2, cls[i], cls[i] * 2000.0 / rates[i], 64,
               rates[i] * 64 / 8000.0);
    printf("other DRAMs   Gb/s per pin  pins  GB/s per device  in a system\n");
    for (i = 0; i < 5; i++) {
        double each = gbps[i] * pins[i] / 8;
        printf("%-14s%12.3f%6d%17.1f  %.1f GB/s, %s\n", other[i], gbps[i], pins[i], each, each * count[i], what[i]);
    }
    printf("DDR4-3200 22-22-22, clock period %.3f ns, burst of 8 = %d clocks\n", tck, burst);
    printf("  row open (hit):        %3d clocks, %6.2f ns\n", cl + burst, (cl + burst) * tck);
    printf("  bank idle (empty):     %3d clocks, %6.2f ns\n", trcd + cl + burst, (trcd + cl + burst) * tck);
    printf("  other row open (miss): %3d clocks, %6.2f ns\n", trp + trcd + cl + burst, (trp + trcd + cl + burst) * tck);
    trc = 32.0 + trp * tck;
    printf("  one bank, random 64-byte lines: one per tRC = tRAS + tRP = %.2f ns, %.2f GB/s of the peak 25.6\n", trc,
           64 / trc);
    return 0;
}
