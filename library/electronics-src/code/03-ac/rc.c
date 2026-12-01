/* An RC circuit charging and discharging, step by time constant, and the time to reach a threshold. */
#include <math.h>
#include <stdio.h>

int main(void)
{
    double r = 10e3, c = 100e-6, v = 5.0, tau = r * c;
    printf("10k and 100 uF from %.0f V: tau = %.2f s, first current %.2f mA\n", v, tau, v / r * 1e3);
    for (int n = 1; n <= 5; n++) {
        double t = n * tau, fall = exp(-t / tau), up = v * (1 - fall);
        printf("  t = %d tau: charged to %.3f V (%.1f%%), %.3f V left discharging (%.1f%%), current %.4f mA\n", n, up,
               up / v * 100, v * fall, fall * 100, v / r * fall * 1e3);
    }
    const double thresholds[] = {1.0, 2.5, 4.0};
    for (int k = 0; k < 3; k++) /* Solve v (1 - e^(-t/tau)) = vth for t. */
        printf("  reaches %.1f V after %.3f s\n", thresholds[k], -tau * log(1 - thresholds[k] / v));
    return 0;
}
