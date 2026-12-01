/* Supply bounce, dV = L di/dt: the dip at a chip's supply pin when its current steps, for
   decoupling capacitors placed further and further away, against the droop of the capacitor's
   own charge. */
#include <stdio.h>

int main(void)
{
    double per_mm = 1e-9;              /* henries per millimetre of thin track, roughly, out and back */
    double step = 0.1, rise = 10e-9;   /* a 100 mA step in 10 ns */
    printf("a %.0f mA step in %.0f ns: di/dt = %.0f mA/ns\n", step * 1000, rise * 1e9, step / rise / 1e6);
    const int lengths[] = {2, 5, 10, 20, 50};
    for (int k = 0; k < 5; k++) {
        int mm = lengths[k];
        double dip = mm * per_mm * step / rise;
        printf("  %2d mm of path, %2.0f nH: the pin dips %5.0f mV, %4.1f%% of 3.3 V\n", mm, mm * per_mm * 1e9,
               dip * 1000, dip / 3.3 * 100);
    }
    printf("with 1 ns edges the 2 mm path dips %.0f mV: faster edges need shorter paths\n",
           2 * per_mm * step / 1e-9 * 1000);
    double allowed = 0.05 * 3.3; /* 5% of the supply */
    double most = allowed / (step / rise);
    printf("to stay within 5%%, %.0f mV, the path may be %.1f nH: no more than %d whole mm\n", allowed * 1000,
           most * 1e9, (int)(most / per_mm));
    const double caps[] = {10e-9, 100e-9, 1e-6};
    for (int k = 0; k < 3; k++) {
        double charge = step * 50e-9; /* the step lasting 50 ns */
        printf("%6.0f nF gives up %.0f nC in 50 ns and droops %6.1f mV\n", caps[k] * 1e9, charge * 1e9,
               charge / caps[k] * 1000);
    }
    return 0;
}
