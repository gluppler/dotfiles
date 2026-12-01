/* Real, reactive and apparent power in a load with a phase angle, and correcting its power factor. */
#include <math.h>
#include <stdio.h>

static const double PI = 3.14159265358979323846;

int main(void)
{
    double v = 230.0, f = 50.0, z_re = 40.0, z_im = 30.0; /* a motor-like load, resistive and inductive */
    double z = hypot(z_re, z_im), phi = atan2(z_im, z_re), i = v / z;
    double p = v * i * cos(phi), q = v * i * sin(phi), s = v * i;
    printf("%.0f V RMS across %.0f + %.0fj ohm: %.2f A, current lags by %.2f deg\n", v, z_re, z_im, i, phi * 180 / PI);
    printf("  P %.1f W, Q %.1f var, S %.1f VA, power factor %.3f\n", p, q, s, p / s);
    double cap = q / (2 * PI * f * v * v); /* a capacitor whose reactive power cancels Q */
    printf("  %.1f uF across it supplies the %.1f var; the line current falls to %.2f A\n", cap * 1e6, q, p / v);
    const char *names[] = {"a resistor", "an ideal inductor", "equal R and X"};
    const double angles[] = {0.0, 90.0, 45.0};
    for (int k = 0; k < 3; k++)
        printf("  %s: power factor %.3f\n", names[k], cos(angles[k] * PI / 180));
    return 0;
}
