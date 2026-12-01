/* How fast storage can move data. A link's payload rate is lanes x line rate x coding efficiency: 8b/10b coding
   spends 10 line bits on every 8 data bits, 128b/130b only 130 on 128, and parallel buses such as SD and eMMC
   spend nothing. Little's law ties throughput to waiting: operations per second = operations in flight /
   latency, so a fast drive only reaches its rating when many requests are queued at once, and a single thread
   reading one 4 KiB block at a time sees a fraction of it. */
#include <stdio.h>

int main(void)
{
    static const char *names[] = {"SD UHS-I, SDR104", "eMMC HS400", "SATA III", "USB 3.2 Gen 2", "UFS 3.1, HS-G4",
                                  "PCIe 3.0 x4", "PCIe 4.0 x4", "PCIe 5.0 x4"};
    static const char *codings[] = {"none", "none", "8b/10b", "128b/132b", "8b/10b", "128b/130b", "128b/130b",
                                    "128b/130b"};
    static const int lanes[] = {4, 8, 1, 1, 2, 4, 4, 4}, nums[] = {1, 1, 8, 128, 8, 128, 128, 128},
                     dens[] = {1, 1, 10, 132, 10, 130, 130, 130}, depths[] = {1, 4, 16, 32, 64, 128};
    static const double rates[] = {0.208, 0.4, 6.0, 10.0, 11.6, 8.0, 16.0, 32.0};
    double block = 4096, latency = 80e-6, most = 800000, card = 2e-3;
    int i;
    printf("link                        lanes  Gb/s per lane  coding    MB/s\n");
    for (i = 0; i < 8; i++)
        printf("%-28s%5d%15.3f  %-9s%7.0f\n", names[i], lanes[i], rates[i], codings[i],
               lanes[i] * rates[i] * nums[i] / dens[i] * 1000 / 8);
    printf("NVMe drive, 4 KiB random reads, %.0f us each, at most %.0f per second\n", latency * 1e6, most);
    printf("  in flight  reads per second    MB/s  latency us\n");
    for (i = 0; i < 6; i++) {
        double iops = depths[i] / latency;
        if (iops > most)
            iops = most;
        printf("%11d%18.0f%8.1f%12.1f\n", depths[i], iops, iops * block / 1e6, depths[i] / iops * 1e6);
    }
    printf("SD card, %.0f ms per 4 KiB read, one at a time: %.0f reads per second, %.2f MB/s\n", card * 1000, 1 / card,
           block / card / 1e6);
    return 0;
}
