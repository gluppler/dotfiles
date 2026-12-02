/* Resistors that measure. A platinum RTD follows the Callendar-Van Dusen equation,
   R = R0 (1 + A T + B T^2), with C (T - 100) T^3 added below 0 C; above 0 C the quadratic solves back
   for T. A strain gauge changes by dR / R = GF e, so little that it sits in a Wheatstone bridge: with
   x = GF e a quarter bridge gives V x / (4 (1 + x / 2)), a half bridge V x / 2 and a full bridge V x. */
#include <math.h>
#include <stdio.h>

static const double R0 = 100.0, A = 3.9083e-3, B = -5.775e-7, C = -4.183e-12; /* Pt100 to IEC 60751 */

/* The resistance of a Pt100 at t C. */
static double pt(double t)
{
    double r = 1 + A * t + B * t * t;
    if (t < 0)
        r = r + C * (t - 100) * t * t * t;
    return R0 * r;
}

/* No minus sign on a value that prints as 0.00. */
static double tidy(double x)
{
    return fabs(x) < 0.005 ? 0.0 : x;
}

int main(void)
{
    double alpha = (pt(100) - pt(0)) / (100 * pt(0));
    printf("Pt100: alpha = (R100 - R0) / (100 R0) = %.6f per C\n", alpha);
    const double temps[] = {-40.0, 0.0, 25.0, 100.0, 200.0, 400.0};
    for (int i = 0; i < 6; i++) {
        double t = temps[i], line = R0 * (1 + alpha * t);
        printf("  %6.1f C: %8.3f ohm; the straight line through 0 and 100 C gives %8.3f ohm, %5.2f C out\n", t, pt(t),
               line, tidy((line - pt(t)) / (alpha * R0)));
    }
    const double rs[] = {110.0, 150.0, 200.0};
    for (int i = 0; i < 3; i++) {
        double t = (-A + sqrt(A * A - 4 * B * (1 - rs[i] / R0))) / (2 * B);
        printf("  %.1f ohm is %.2f C, and %.2f C gives back %.3f ohm\n", rs[i], t, t, pt(t));
    }
    const double currents[] = {1e-3, 5e-3};
    for (int i = 0; i < 2; i++) {
        double watts = currents[i] * currents[i] * pt(0);
        printf("  %.0f mA through it at 0 C: %.2f mW, reading %.2f C high in a mount that warms it 0.2 C per mW\n",
               currents[i] * 1e3, watts * 1e3, watts * 1e3 * 0.2);
    }
    double gf = 2.0, ohms = 350.0, volts = 5.0;
    printf("strain gauge, %.0f ohm, gauge factor %.1f, bridge fed %.0f V; outputs in mV:\n", ohms, gf, volts);
    const int strains[] = {100, 500, 1000};
    for (int i = 0; i < 3; i++) {
        double x = gf * strains[i] * 1e-6;
        double quarter = volts * x / (4 * (1 + x / 2));
        printf("  %4d microstrain: dR %.3f ohm; quarter %.4f (%.2f%% under the straight line), half %.4f, full %.4f\n",
               strains[i], ohms * x, quarter * 1e3, (volts * x / 4 - quarter) / (volts * x / 4) * 100,
               volts * x / 2 * 1e3, volts * x * 1e3);
    }
    return 0;
}
