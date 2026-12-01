/* Capacitors across the mains. An X2 capacitor between line and neutral keeps its charge when the
   plug is pulled, so a bleeder resistor drains it: V(t) = V0 e^(-t / R C). The older rule of IEC
   60950-1 was a time constant RC of at most 1 s. A Y2 capacitor from line to earth passes a leakage
   current I = 2 pi f C V into the earth wire, which safety standards cap. */
#include <math.h>
#include <stdio.h>

int main(void)
{
    const double PI = 3.14159265358979323846;
    double vrms = 230.0, f = 50.0, c = 470e-9;
    double peak = vrms * sqrt(2);
    printf("230 V mains peaks at %.1f V; 470 nF of X2 carries %.2f mA while plugged in, and needs R <= %.3f Mohm for "
           "RC <= 1 s\n",
           peak, 2 * PI * f * c * vrms * 1e3, 1 / c / 1e6);
    const double rs[] = {1.0e6, 2.0e6, 3.3e6};
    for (int i = 0; i < 3; i++) {
        double tau = rs[i] * c;
        printf("  %.1f Mohm: RC %.3f s (%s the rule), under 60 V after %.2f s, %.2f mW wasted while plugged in\n",
               rs[i] / 1e6, tau, tau <= 1.0 ? "meets" : "fails", tau * log(peak / 60), vrms * vrms / rs[i] * 1e3);
    }
    printf("  2.0 Mohm as two 1.0 Mohm in series: %.1f V peak across each\n", peak / 2);
    const double cys[] = {1e-9, 2.2e-9, 4.7e-9};
    for (int i = 0; i < 3; i++)
        printf("Y2 of %.1f nF from line to earth: %6.1f uA into the earth wire\n", cys[i] * 1e9,
               2 * PI * f * cys[i] * vrms * 1e6);
    return 0;
}
