/* Transformers. An ideal transformer with N1 and N2 turns gives V2 = V1 N2 / N1 and I2 = I1 N1 / N2,
   so a load Z_L looks like (N1 / N2)^2 Z_L from the primary. The flux the core can carry limits the
   volts per turn: for a sine, V_rms = 4.44 f N A_e B_peak, and for a square wave the 4.44 becomes 4.
   A current transformer gives a secondary current I_p / N into a burden resistor. A flyback
   transformer stores L I_pk^2 / 2 in its gap each cycle and so passes P = L I_pk^2 f / 2. */
#include <math.h>
#include <stdio.h>

int main(void)
{
    printf("230 V to 12 V: turns ratio %.2f to 1\n", 230 / 12.0);
    printf("an 8 ohm speaker through a 10:1 transformer looks like %.0f ohm\n", 8 * 10.0 * 10.0);
    double f = 50.0, ae = 10e-4, bpk = 1.2; /* Hz, m^2 (10 cm2 of steel), T */
    double per_volt = 1 / (4.44 * f * ae * bpk);
    int primary = (int)ceil(230 * per_volt);
    printf("mains, 50 Hz, 10 cm2 of steel at 1.2 T: %.3f turns a volt, %d turns for 230 V\n", per_volt, primary);
    const double regulations[] = {0.05, 0.10};
    for (int i = 0; i < 2; i++) {
        int secondary = (int)ceil(12 * (1 + regulations[i]) * per_volt);
        printf("  12 V at full load with %.0f %% regulation: %d turns, %.2f V unloaded\n", regulations[i] * 100,
               secondary, secondary / per_volt);
    }
    const double fqs[] = {100e3, 500e3}, bs[] = {0.10, 0.05};
    for (int i = 0; i < 2; i++)
        printf("ferrite, %.0f kHz, 50 mm2 at %.0f mT: %.2f V a turn for a square wave\n", fqs[i] / 1e3, bs[i] * 1000,
               4.0 * fqs[i] * 50e-6 * bs[i]);
    int ratio = 1000;
    const double burdens[] = {10.0, 50.0};
    for (int i = 0; i < 2; i++)
        printf("current transformer 1:%d, 20 A through it, into %.0f ohm: %.0f mA, %.2f V\n", ratio, burdens[i],
               20.0 / ratio * 1000, 20.0 / ratio * burdens[i]);
    double ell = 200e-6;
    f = 100e3;
    const double ipks[] = {1.0, 1.5};
    for (int i = 0; i < 2; i++)
        printf("flyback, 200 uH at 100 kHz, peak %.1f A: %.1f uJ a cycle, %.1f W\n", ipks[i],
               ell * ipks[i] * ipks[i] / 2 * 1e6, ell * ipks[i] * ipks[i] * f / 2);
    printf("for 30 W the peak must reach %.3f A\n", sqrt(2 * 30 / (ell * f)));
    return 0;
}
