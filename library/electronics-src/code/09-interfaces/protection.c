/* An input series resistor: the least that keeps the clamp diode's current within 1 mA, the
   standard value above it, the power it takes, and the filter it makes with the pin. */
#include <stdio.h>

static const double PI = 3.14159265358979323846;
static const int E12[12] = {10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82};

/* The smallest E12 value, from 10 ohms up, that is at least `ohms`. */
static int e12_up(double ohms)
{
    for (int decade = 1;; decade *= 10)
        for (int k = 0; k < 12; k++)
            if (E12[k] * decade >= ohms)
                return E12[k] * decade;
}

int main(void)
{
    double clamp = 0.001; /* A the clamp diode may carry */
    const int inputs[] = {12, 24, 12, 48};
    const double supplies[] = {3.3, 3.3, 5.0, 5.0};
    for (int k = 0; k < 4; k++) {
        int vin = inputs[k];
        double vdd = supplies[k], least = (vin - vdd - 0.3) / clamp;
        int fit = e12_up(least);
        double current = (vin - vdd - 0.3) / fit;
        printf("%2d V into a %.1f V pin: at least %5.0f ohms, fit %5d: %.2f mA, %5.2f mW; with 10 pF of pin, a cutoff "
               "of %.2f MHz\n",
               vin, vdd, least, fit, current * 1000, current * current * fit * 1000, 1 / (2 * PI * fit * 10e-12) / 1e6);
    }
    return 0;
}
