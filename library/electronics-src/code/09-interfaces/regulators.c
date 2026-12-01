/* Regulators: a linear regulator's heat and efficiency; a synchronous buck converter run step by
   step through its switching cycles, against D V_in and the ripple formulas; and boost duty cycles. */
#include <stdio.h>

int main(void)
{
    double vin = 12.0, vout = 3.3, load = 1.0;
    printf("linear, %.0f V to %.1f V at %.0f A: %.1f W of heat, %.1f%% efficient\n", vin, vout, load,
           (vin - vout) * load, vout / vin * 100);
    double fs = 500e3, inductor = 10e-6, capacitor = 100e-6, resistor = 3.3; /* 500 kHz, 10 uH, 100 uF, a 1 A load */
    double d = vout / vin;
    int steps = 40;                   /* time steps in each switching period */
    int on = (int)(d * steps + 0.5);  /* steps with the switch on: 11, so D = 0.275 exactly */
    double dt = 1 / fs / steps, il = 0.0, vc = 0.0;
    double low = 0, high = 0, v_low = 0, v_high = 0, total = 0;
    printf("buck at D = %.3f, from rest:\n", (double)on / steps);
    for (int period = 1; period <= 4000; period++) {
        low = 1e9, high = -1e9, v_low = 1e9, v_high = -1e9, total = 0.0;
        for (int k = 0; k < steps; k++) {
            double vsw = k < on ? vin : 0.0;          /* the switch node: V_in, or ground through the lower switch */
            il += (vsw - vc) / inductor * dt;         /* L di/dt = v_sw - v_out */
            vc += (il - vc / resistor) / capacitor * dt; /* C dv/dt = i_L - v_out / R */
            low = il < low ? il : low;
            high = il > high ? il : high;
            v_low = vc < v_low ? vc : v_low;
            v_high = vc > v_high ? vc : v_high;
            total += vc;
        }
        if (period == 50 || period == 250 || period == 500 || period == 1000 || period == 2000 || period == 4000)
            printf("  after %3.1f ms: V_out %.4f V, inductor current %.4f to %.4f A\n", period * 2 / 1000.0,
                   total / steps, low, high);
    }
    printf("settled: V_out %.4f V against D V_in = %.4f V\n", total / steps, (double)on / steps * vin);
    printf("inductor ripple %.4f A against (V_in - V_out) D / (f_s L) = %.4f A\n", high - low,
           (vin - vout) * d / (fs * inductor));
    printf("output ripple %.3f mV against dI / (8 f_s C) = %.3f mV\n", (v_high - v_low) * 1000,
           (high - low) / (8 * fs * capacitor) * 1000);
    const double targets[] = {5.0, 9.0, 12.0};
    for (int k = 0; k < 3; k++)
        printf("boost from a 3.7 V cell to %4.1f V: D = 1 - V_in / V_out = %.3f\n", targets[k], 1 - 3.7 / targets[k]);
    return 0;
}
