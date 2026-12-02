/* A ferrite bead: a lossy inductor. Below a few megahertz it is a small inductance; higher up the
   ferrite's losses make it a resistance, which turns noise into heat. A model: L, R and C in parallel,
   in series with the resistance of the conductor, gives |Z| = sqrt(R_s^2 + X^2) as datasheets plot it.
   Between a source Zs and a load Zl it attenuates by IL = 20 log10 |Zs + Zl + Zb| / |Zs + Zl|. Direct
   current saturates the ferrite and lowers its impedance. The model's numbers are illustrative. */
#include <math.h>
#include <stdio.h>

static const double PI = 3.14159265358979323846;
static const double rdc = 0.15, ell0 = 1.5e-6, rp = 800.0, cp = 0.25e-12; /* ohm, H, ohm, F */

/* Series resistance and reactance of the bead at fq with a direct current through it. */
static void bead(double fq, double amps, double *r, double *x)
{
    double w = 2 * PI * fq;
    double ell = ell0 / (1 + amps / 0.3);
    double g = 1 / rp, b = w * cp - 1 / (w * ell); /* admittance of the parallel L, R and C */
    double mag = g * g + b * b;
    *r = rdc + g / mag;
    *x = -b / mag;
}

int main(void)
{
    printf("    MHz        R        X      |Z|   |Z| at 0.5 A   loss in 50 ohm   on a 0.1 ohm supply\n");
    const double fqs[] = {1e6, 10e6, 30e6, 100e6, 300e6, 1e9};
    for (int i = 0; i < 6; i++) {
        double r, x, r5, x5;
        bead(fqs[i], 0.0, &r, &x);
        bead(fqs[i], 0.5, &r5, &x5);
        double signal = 20 * log10(hypot(100 + r, x) / 100), supply = 20 * log10(hypot(0.1 + r, x) / 0.1);
        printf("%7.0f %8.1f %8.1f %8.1f %11.1f %13.1f dB %15.1f dB\n", fqs[i] / 1e6, r, x, hypot(r, x), hypot(r5, x5),
               signal, supply);
    }
    double c = 10e-6, esr = 0.010; /* the capacitor after the bead */
    double f0 = 1 / (2 * PI * sqrt(ell0 * c));
    double gain = sqrt(ell0 / c) / (rdc + esr);
    printf("bead with 10 uF after it: resonates at %.1f kHz and there gains x%.2f (%.1f dB) instead of filtering\n",
           f0 / 1e3, gain, 20 * log10(gain));
    double extra = 2 * sqrt(ell0 / c) - rdc - esr;
    printf("about %.2f ohm more in series, or a lossy capacitor, brings Q down to 0.5 and the peak goes\n", extra);
    return 0;
}
