/* Setting a PLL. The reference is divided by M, the VCO runs at N times that, and the output is the VCO
   divided by P: f_out = f_in N / (M P). The comparison frequency f_in / M and the VCO each have a working
   range, so the search tries every M, N and P that keeps both in range and keeps the closest output. Ties go
   to the smallest M: the highest comparison frequency gives the least jitter. All in whole kilohertz. */
#include <stdio.h>

int main(void)
{
    const long long fin = 25000;
    const long long targets[] = {168000, 180000, 100000, 72000, 133000, 147456};
    printf("25 MHz crystal; f_in / M from 1 to 2 MHz, VCO from 100 to 432 MHz, P = 2, 4, 6 or 8\n");
    for (int t = 0; t < 6; t++) {
        long long target = targets[t], berr = 0, bm = 0, bn = 0, bp = 0;
        int found = 0;
        for (long long m = 2; m < 64; m++) {
            if (fin < 1000 * m || fin > 2000 * m)
                continue;
            for (long long n = 50; n < 433; n++) {
                if (fin * n < 100000 * m || fin * n > 432000 * m)
                    continue;
                for (long long p = 2; p <= 8; p += 2) {
                    long long err = fin * n - target * m * p;
                    if (err < 0)
                        err = -err;
                    if (!found || err * bm * bp < berr * m * p) {
                        found = 1;
                        berr = err;
                        bm = m;
                        bn = n;
                        bp = p;
                    }
                }
            }
        }
        double out = fin * 1000.0 * bn / (bm * bp);
        double ppm = (out - target * 1000.0) / (target * 1000.0) * 1e6;
        printf("  %8.3f MHz: M %2lld, N %3lld, P %lld: VCO %8.3f MHz, out %10.6f MHz, %8.1f ppm\n", target / 1000.0, bm, bn,
               bp, fin / 1000.0 * bn / bm, out / 1e6, ppm);
    }
    return 0;
}
