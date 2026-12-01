/* A brushed DC motor from its constants: no-load speed, stall torque and current, the most
   power; then speed, current, power and efficiency across the load with friction, the
   best-efficiency point, and a gearbox. */
#include <math.h>
#include <stdio.h>

static const double PI = 3.14159265358979323846;

int main(void)
{
    double V = 12.0, R = 2.0, K = 0.02; /* volts, ohms, and k_e = k_t, in V s/rad or N m/A */
    double I0 = 0.3;                    /* the no-load current, 5% of stall: friction inside the motor */
    double w0 = V / K, t_stall = K * V / R, i_stall = V / R;
    printf("no-load speed V/k_e = %.0f rad/s, %.0f rpm\n", w0, w0 * 60 / (2 * PI));
    printf("stall: current V/R = %.1f A, torque k_t V/R = %.3f N m\n", i_stall, t_stall);
    printf("most power, at half the stall torque: tau_stall omega_0 / 4 = %.2f W\n", t_stall * w0 / 4);
    printf("with friction, 0.3 A of the current turns nothing:\n");
    printf("  torque (N m)  speed (rpm)  current (A)  power (W)  efficiency\n");
    const double fractions[] = {0.0, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 0.9};
    for (int k = 0; k < 8; k++) {
        double tau = fractions[k] * (t_stall - K * I0); /* output torque, a fraction of what is left at stall */
        double i = tau / K + I0, w = (V - i * R) / K;
        printf("  %12.4f  %11.0f  %11.3f  %9.3f  %9.1f%%\n", tau, w * 60 / (2 * PI), i, tau * w, tau * w / (V * i) * 100);
    }
    double best = 0.0, best_i = 0.0;
    for (int n = 0; n <= 5700; n++) { /* every milliamp from I_0 to stall */
        double i = I0 + n * 0.001;
        double efficiency = (K * i - K * I0) * ((V - i * R) / K) / (V * i);
        if (efficiency > best) {
            best = efficiency;
            best_i = i;
        }
    }
    printf("peak efficiency %.1f%% at %.3f A; sqrt(I_0 I_stall) = %.3f A\n", best * 100, best_i, sqrt(I0 * i_stall));
    int n = 30;
    double eta = 0.8; /* gear ratio and gearbox efficiency */
    printf("through %d:1 gears at %.0f%%, half stall torque becomes %.3f N m at %.1f rpm\n", n, eta * 100,
           eta * n * t_stall / 2, w0 / 2 / n * 60 / (2 * PI));
    return 0;
}
