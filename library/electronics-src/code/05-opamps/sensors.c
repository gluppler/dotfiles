/* A photodiode's transimpedance amplifier, and an instrumentation amplifier reading a load cell. */
#include <stdio.h>

int main(void)
{
    double rf = 1e6, rail = 3.3;
    const double currents[] = {10e-9, 100e-9, 1e-6, 5e-6};
    for (int k = 0; k < 4; k++) {
        double v = currents[k] * rf;
        if (v <= rail)
            printf("photodiode %5.0f nA through 1M: %.3f V\n", currents[k] * 1e9, v);
        else
            printf("photodiode %5.0f nA through 1M: %.3f V asked, clipped at %.1f V\n", currents[k] * 1e9, v, rail);
    }
    const double rgs[] = {49.4, 499.0, 5490.0};
    for (int k = 0; k < 3; k++)
        printf("AD620 with R_G %6.1f ohm: gain %6.1f\n", rgs[k], 1 + 49.4e3 / rgs[k]);
    /* A 2 mV/V load cell, 5 V across it, 10 kg full scale. */
    double sensitivity = 2e-3, excitation = 5.0, capacity = 10.0, gain = 1 + 49.4e3 / 499.0;
    const double loads[] = {0.0, 2.5, 10.0};
    for (int k = 0; k < 3; k++) {
        double v_in = sensitivity * excitation * loads[k] / capacity;
        printf("load cell at %4.1f kg: %.3f mV in, %.4f V out at gain %.1f\n", loads[k], v_in * 1e3, v_in * gain, gain);
    }
    return 0;
}
