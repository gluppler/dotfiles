/* The diode equation, an LED's series resistor, and a rectifier's ripple. */
#include <math.h>
#include <stdio.h>

static const double BOLTZMANN = 1.380649e-23, CHARGE = 1.602176634e-19;
static const int E12[] = {10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82}; /* standard values in each decade */

/* V_T = k T / q. */
static double thermal_voltage(double celsius) { return BOLTZMANN * (celsius + 273.15) / CHARGE; }

/* I = I_S (e^(V / (n V_T)) - 1). */
static double diode_current(double v, double i_s, double n, double vt) { return i_s * (exp(v / (n * vt)) - 1); }

/* The diode equation solved for V. */
static double diode_voltage(double i, double i_s, double n, double vt) { return n * vt * log(i / i_s + 1); }

/* The smallest E12 value at least r, so the current comes out no larger than asked. */
static double standard_above(double r)
{
    double decade = 1.0;
    while (decade * 10 <= r)
        decade *= 10;
    for (int k = 0; k < 12; k++)
        if (E12[k] * decade / 10 >= r)
            return E12[k] * decade / 10;
    return 10 * decade;
}

int main(void)
{
    double vt = thermal_voltage(25.0), i_s = 2.52e-9, n = 1.752; /* a small-signal silicon diode */
    printf("V_T: %.2f mV at 25 C, %.2f mV at 85 C\n", vt * 1e3, thermal_voltage(85.0) * 1e3);
    const double volts[] = {0.4, 0.5, 0.6, 0.7}, amps[] = {0.1e-3, 1e-3, 10e-3};
    for (int k = 0; k < 4; k++)
        printf("  %.1f V forward: %9.4f mA\n", volts[k], diode_current(volts[k], i_s, n, vt) * 1e3);
    for (int k = 0; k < 3; k++)
        printf("  %4.1f mA needs %.4f V\n", amps[k] * 1e3, diode_voltage(amps[k], i_s, n, vt));
    printf("  each tenfold current adds n V_T ln 10 = %.1f mV\n", n * vt * log(10) * 1e3);
    const double leds[][3] = {{5.0, 2.0, 10e-3}, {3.3, 2.0, 5e-3}, {3.3, 3.0, 10e-3}};
    for (int k = 0; k < 3; k++) {
        double supply = leds[k][0], vf = leds[k][1], r = (supply - vf) / leds[k][2], std = standard_above(r);
        printf("LED at %.1f V from %.1f V for %.0f mA: %.0f ohm, use %.0f ohm for %.2f mA, %.1f mW in it\n", vf, supply,
               leds[k][2] * 1e3, r, std, (supply - vf) / std * 1e3, (supply - vf) * (supply - vf) / std * 1e3);
    }
    const double caps[] = {2200e-6, 4700e-6, 10000e-6};
    for (int k = 0; k < 3; k++)
        printf("full-wave at 50 Hz, 1 A load, %.0f uF: ripple %.2f V\n", caps[k] * 1e6, 1.0 / (2 * 50.0 * caps[k]));
    printf("for 1 V of ripple at 0.5 A and 60 Hz: C = %.0f uF\n", 0.5 / (2 * 60.0 * 1.0) * 1e6);
    return 0;
}
