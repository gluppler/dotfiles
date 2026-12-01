/* A common-mode choke: two windings on one core, wound so that the outgoing and returning currents of
   a signal or supply drive opposite fluxes, which cancel, while noise flowing out on both wires
   together drives the same flux in both. With inductance L per winding and mutual inductance M = k L,
   common-mode current, shared by the two windings in parallel, meets j w (L + M) / 2, while the wanted
   current, passing through both in series, meets only j w 2 (L - M), the leakage inductance. The
   capacitance across each winding limits it at high frequency. The 25 ohm load is the pair of 50 ohm
   line networks of a conducted-emission test, in parallel. */
#include <math.h>
#include <stdio.h>

int main(void)
{
    const double PI = 3.14159265358979323846;
    double ell = 2e-3, k = 0.998, cw = 4e-12; /* H per winding, coupling, F across each winding */
    double m = k * ell;
    double cm = (ell + m) / 2, dm = 2 * (ell - m);
    double f0 = 1 / (2 * PI * sqrt(cm * 2 * cw));
    printf("2 mH a winding, coupling %.3f: common mode (L + M) / 2 = %.3f mH, differential 2 (L - M) = %.1f uH, "
           "resonance with 4 pF a winding at %.2f MHz\n", k, cm * 1e3, dm * 1e6, f0 / 1e6);
    printf("     MHz   common mode |Z|   attenuation into 25 ohm   differential |Z|\n");
    const double fqs[] = {0.15, 0.5, 1.0, 3.0, 10.0, 30.0};
    for (int i = 0; i < 6; i++) {
        double w = 2 * PI * fqs[i] * 1e6;
        double zc = w * cm / fabs(1 - w * w * cm * 2 * cw); /* both windings in parallel, with both capacitances */
        double zd = w * dm;
        double loss = 20 * log10(hypot(25, zc) / 25);
        printf("%8.2f %15.0f ohm %18.1f dB %17.2f ohm\n", fqs[i], zc, loss, zd);
    }
    double amps = 3.0;
    int turns = 20;
    printf("%.0f A out on one wire and back on the other: the core sees %d x (%.0f - %.0f) = 0 ampere-turns, so the load "
           "current cannot saturate it\n", amps, turns, amps, amps);
    printf("a 10 mA common-mode current sees all %.1f ampere-turns\n", turns * 0.010);
    return 0;
}
