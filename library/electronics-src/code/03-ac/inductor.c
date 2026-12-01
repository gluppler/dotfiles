/* An inductor's voltage and energy, the RL current rise, and an ideal transformer. */
#include <math.h>
#include <stdio.h>

int main(void)
{
    double l = 10e-3, di = 0.1, dt = 1e-6;
    printf("10 mH whose %.0f mA stops in %.0f us: v = L di/dt = %.0f V\n", di * 1e3, dt * 1e6, l * di / dt);
    double v = 12.0, r = 10.0;
    l = 100e-3;
    double tau = l / r;
    printf("12 V across 10 ohm and 100 mH: tau = %.0f ms, current heads for %.2f A\n", tau * 1e3, v / r);
    for (int n = 1; n <= 5; n++) {
        double t = n * tau, i = v / r * (1 - exp(-t / tau));
        printf("  t = %d tau: %.4f A, storing %.2f mJ\n", n, i, 0.5 * l * i * i * 1e3);
    }
    const double cases[][3] = {{230.0, 12.0, 4.0}, {120.0, 5.0, 1.0}};
    for (int k = 0; k < 2; k++) {
        double vp = cases[k][0], vs = cases[k][1], load = cases[k][2];
        double n = vp / vs, i_s = vs / load; /* turns ratio N_p / N_s */
        printf("%.0f V to %.0f V: %.2f turns to 1; %.2f A out takes %.1f mA in; the %.0f ohm load looks like %.0f ohm\n",
               vp, vs, n, i_s, i_s / n * 1e3, load, n * n * load);
    }
    double n = 10.0;
    printf("an 8 ohm speaker through a %.0f:1 transformer looks like %.0f ohm\n", n, n * n * 8);
    return 0;
}
