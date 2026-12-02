/* PID control of three lags in a row, the plant 1/(s + 1)^3, as the graph on this page:
   P, PI and PID gains, and the Ziegler-Nichols rule. */
#include <math.h>
#include <stdio.h>

#define STEPS 2000

static const double PI = 3.14159265358979323846, DT = 0.01;
static double ys[STEPS + 1]; /* the step response, at t = 0, DT, 2 DT and so on */

static void simulate(double kp, double ki, double kd)
{
    double integral = 0.0, last = 0.0, low = -10.0, high = 10.0, x[3] = {0.0, 0.0, 0.0};
    int started = 0;
    ys[0] = 0.0;
    for (int n = 0; n < STEPS; n++) {
        double error = 1.0 - x[2];
        /* Differentiate the measurement, not the error: no kick when the setpoint jumps. */
        double rate = started ? (x[2] - last) / DT : 0.0;
        started = 1;
        last = x[2];
        double trial = integral + ki * error * DT;
        double u = kp * error + trial - kd * rate;
        if (low < u && u < high) /* anti-windup: stop integrating while the output is pinned */
            integral = trial;
        u = u < low ? low : u > high ? high : u;
        x[0] += (u - x[0]) * DT;
        x[1] += (x[0] - x[1]) * DT;
        x[2] += (x[1] - x[2]) * DT;
        ys[n + 1] = x[2];
    }
}

static double summary(const char *name, double kp, double ki, double kd)
{
    simulate(kp, ki, kd);
    double steady = ys[STEPS], peak = ys[0], rise = 0.0, settle = 0.0;
    for (int i = 0; i <= STEPS; i++)
        peak = ys[i] > peak ? ys[i] : peak;
    for (int i = 0; i <= STEPS; i++)
        if (ys[i] >= 0.9 * steady) {
            rise = i * DT;
            break;
        }
    for (int i = STEPS; i >= 0; i--)
        if (fabs(ys[i] - steady) > 0.02 * steady) {
            settle = i * DT;
            break;
        }
    printf("%-3s K_p %.2f, K_i %.2f, K_d %.2f: final %.3f, peak %.3f, 90%% at %5.2f s, within 2%% after %5.2f s\n",
           name, kp, ki, kd, steady, peak, rise, settle);
    return steady;
}

int main(void)
{
    double steady = summary("P", 2.0, 0.0, 0.0);
    printf("    e_ss = 1 / (1 + K_p P(0)) = %.3f, and 1 - final = %.3f\n", 1 / (1 + 2.0), 1 - steady);
    summary("PI", 1.2, 0.5, 0.0);
    summary("PID", 3.0, 0.7, 2.5);
    double ku = 8.0, tu = 2 * PI / sqrt(3);
    double kp = 0.6 * ku, ti = tu / 2, td = tu / 8;
    printf("Ziegler-Nichols from K_u %.0f, T_u %.3f s: K_p %.2f, K_i %.3f, K_d %.3f\n", ku, tu, kp, kp / ti, kp * td);
    summary("Z-N", 4.8, 2.65, 2.18);
    return 0;
}
