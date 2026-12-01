/* An NTC thermistor in a divider read by a 12-bit ADC, as in the figure: resistance, voltage and
   code at each temperature, the temperature read back through the beta equation, and the
   resolution near room temperature. */
#include <math.h>
#include <stdio.h>

static const double R0 = 10e3, T0 = 298.15, BETA = 3950.0, VREF = 3.3; /* 10k at 25 C on top, 10k below */

static double resistance(double celsius) { return R0 * exp(BETA * (1 / (celsius + 273.15) - 1 / T0)); }

/* 1/T = 1/T0 + ln(R/R0)/beta, from the middle of the ADC step. */
static double temperature(int code)
{
    double v = (code + 0.5) * VREF / 4096, r = R0 * (VREF - v) / v;
    return 1 / (1 / T0 + log(r / R0) / BETA) - 273.15;
}

int main(void)
{
    printf("   C       R     V_out  code  read back\n");
    const int temps[] = {-20, 0, 25, 50, 75, 100};
    for (int k = 0; k < 6; k++) {
        double r = resistance(temps[k]), v = VREF * R0 / (R0 + r);
        int code = (int)(v / VREF * 4096);
        printf("%4d %9.1f  %.4f  %4d  %7.2f\n", temps[k], r, v, code, temperature(code));
    }
    int code = (int)(VREF * R0 / (R0 + resistance(25)) / VREF * 4096);
    printf("near 25 C one count is %.4f degrees\n", temperature(code + 1) - temperature(code));
    double r = resistance(-20);
    printf("at -20 C the ADC sees %.0f ohms of source: add the 100 nF capacitor\n", r * R0 / (r + R0));
    return 0;
}
