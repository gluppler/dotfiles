/* Decoupling an IC. Supplying a step of current dI for a time dt while the rail falls by no more
   than dV takes C >= dI dt / dV. The network must also stay below a target impedance Zt = k dV / dI;
   n equal capacitors in parallel give n C and L / n, so n >= 2 L / (Zt tr) of them hold it under the
   target up to 1 / (pi tr). Two different values in parallel resonate against each other between
   their own resonances, at f = 1 / (2 pi sqrt((L1 + L2) C1 C2 / (C1 + C2))), where the impedance peaks. */
#include <math.h>
#include <stdio.h>

static const double PI = 3.14159265358979323846;

/* |Z| of two branches, each C, L and R in series, in parallel: |Za Zb| / |Za + Zb|. */
static double pair(double fq, const double a[3], const double b[3])
{
    double w = 2 * PI * fq;
    double xa = w * a[1] - 1 / (w * a[0]), xb = w * b[1] - 1 / (w * b[0]);
    return hypot(a[2] * b[2] - xa * xb, a[2] * xb + xa * b[2]) / hypot(a[2] + b[2], xa + xb);
}

int main(void)
{
    double rail = 1.0, share = 0.03, step = 4.0, rise = 1e-9, settle = 2e-6; /* V, allowed droop, A, s, regulator */
    double droop = rail * share;
    printf("a %.0f A step on a %.1f V rail, held within %.0f%% (%.0f mV):\n", step, rail, share * 100, droop * 1000);
    printf("  for one %.0f ns edge: C >= %.3f uF\n", rise * 1e9, step * rise / droop * 1e6);
    printf("  until the regulator answers in %.0f us: C >= %.1f uF of bulk\n", settle * 1e6, step * settle / droop * 1e6);
    double zt = 2 * droop / step; /* k = 2: about half the current of an edge lies below 1 / (pi tr) */
    double ell = 1.25e-9;         /* each capacitor as mounted: its own ESL with its pads and vias */
    int count = (int)ceil(2 * ell / (zt * rise));
    printf("  target %.1f mOhm up to %.0f MHz: at least %d capacitors of %.2f nH\n", zt * 1000, 1 / (PI * rise) / 1e6,
           count, ell * 1e9);
    printf("plane pair of 3807 pF holds a 2 W, 1.8 V load within 5%% for %.2f ns\n", 3807e-12 * 0.05 * 1.8 * 1.8 / 2 * 1e9);
    const double big[3] = {1e-6, 1e-9, 0.010}, small[3] = {10e-9, 1e-9, 0.010}, twin[3] = {1e-6, 1e-9, 0.010};
    printf("1 uF with 1 nH alone resonates at %.2f MHz\n", 1 / (2 * PI * sqrt(big[1] * big[0])) / 1e6);
    printf("10 nF with 1 nH alone resonates at %.2f MHz\n", 1 / (2 * PI * sqrt(small[1] * small[0])) / 1e6);
    double far = 1 / (2 * PI * sqrt((big[1] + small[1]) * big[0] * small[0] / (big[0] + small[0])));
    printf("together they resonate against each other at %.2f MHz, where |Z| = %.3f Ohm\n", far / 1e6,
           pair(far, big, small));
    printf("    MHz   1 uF + 10 nF   1 uF + 1 uF\n");
    const double freqs[] = {1e6, 3e6, 10e6, 20e6, 30e6, far, 40e6, 50e6, 100e6, 300e6};
    for (int i = 0; i < 10; i++)
        printf("%7.2f   %10.4f   %10.4f\n", freqs[i] / 1e6, pair(freqs[i], big, small), pair(freqs[i], big, twin));
    return 0;
}
