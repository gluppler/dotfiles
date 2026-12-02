/* Choosing a buck converter's inductor. The inductor current rises while the switch joins it to the
   input and falls while it joins it to ground, by dI = (Vin - Vout) D / (L f) each cycle, where
   D = Vout / Vin. A ripple of 20 to 40 % of the load current is usual. The peak, I + dI / 2, must stay
   below the saturation current, and the rms, sqrt(I^2 + dI^2 / 12), heats the winding resistance.
   The last part steps the inductor current one clock at a time, in whole units, as hardware would. */
#include <math.h>
#include <stdio.h>

int main(void)
{
    double vin = 12.0, iout = 3.0, f = 500e3, dcr = 0.020; /* V, A, Hz, ohm */
    const double E6[] = {1.0, 1.5, 2.2, 3.3, 4.7, 6.8, 10.0, 15.0, 22.0}; /* uH */
    printf("12 V in, 3 A out, 500 kHz, aiming for 30 %% ripple:\n");
    const double vouts[] = {5.0, 3.3, 1.2};
    for (int i = 0; i < 3; i++) {
        double vout = vouts[i], d = vout / vin;
        double want = (vin - vout) * d / (f * 0.3 * iout), ell = 0.0;
        for (int k = 0; k < 9; k++)
            if (E6[k] * 1e-6 >= want) {
                ell = E6[k] * 1e-6;
                break;
            }
        double ripple = (vin - vout) * d / (ell * f);
        double rms = sqrt(iout * iout + ripple * ripple / 12);
        printf("  %.1f V: D %.3f, L >= %.2f uH, use %.1f uH: ripple %.3f A, peak %.3f A, rms %.3f A, %.0f mW in 20 mOhm\n",
               vout, d, want * 1e6, ell * 1e6, ripple, iout + ripple / 2, rms, rms * rms * dcr * 1000);
    }
    /* 200 clocks of 10 ns a cycle; the switch is on for 55 of them, D = 0.275 = 3.3 / 12. With 4.7 uH the
       current climbs (12 - 3.3) V x 10 ns / 4.7 uH a clock while on and falls 3.3 V x 10 ns / 4.7 uH while
       off: 145 and 55 units of the same size, so a cycle ends where it began. */
    double unit = (12.0 - 3.3) * 10e-9 / 4.7e-6 / 145;
    int count = 0, units = 0, low = 0, high = 0, ends[3], n = 0;
    for (int step = 0; step < 600; step++) {
        units += count < 55 ? 145 : -55;
        count = count == 199 ? 0 : count + 1;
        if (units < low)
            low = units;
        if (units > high)
            high = units;
        if (count == 0)
            ends[n++] = units;
    }
    printf("stepped model, 200 clocks a cycle, on for 55: +145 units a clock on, -55 off\n");
    printf("  at the end of each cycle: %d %d %d units, so no drift\n", ends[0], ends[1], ends[2]);
    double swing = (high - low) * unit;
    printf("  swing %d units of %.4f mA = %.3f A, from %.3f to %.3f A about 3 A\n", high - low, unit * 1000, swing,
           iout - swing / 2, iout + swing / 2);
    return 0;
}
