/* A chip resistor at high frequency: R in series with its inductance L, with capacitance C across
   both, so Z = (R + j w L) / (1 - w^2 L C + j w R C). Low values turn inductive, high values
   capacitive, and a value near sqrt(L / C) stays flat the longest. Then a leaded 22 Mohm part with
   0.5 pF across it. */
#include <math.h>
#include <stdio.h>

static const double L = 0.5e-9, C = 0.05e-12; /* about right for an 0603 part: 0.5 nH, and 0.05 pF across it */
static const double PI = 3.14159265358979323846;

/* Magnitude and phase in degrees of the impedance at frequency f. */
static void z(double r, double f, double *mag, double *phase)
{
    double w = 2 * PI * f;
    double a = r, b = w * L;
    double c = 1 - w * w * L * C, d = w * r * C;
    *mag = sqrt(a * a + b * b) / sqrt(c * c + d * d);
    *phase = (atan2(b, a) - atan2(d, c)) * 180 / PI;
}

/* No minus sign on a value that prints as 0.0. */
static double tidy(double x)
{
    return fabs(x) < 0.05 ? 0.0 : x;
}

int main(void)
{
    const double rs[] = {1.0, 10.0, 100.0, 1e3, 10e3, 1e6};
    const double fs[] = {1e6, 1e7, 1e8, 1e9, 3e9};
    printf("sqrt(L / C) = %.1f ohm\n", sqrt(L / C));
    printf("|Z| / R and phase in degrees at 1 MHz, 10 MHz, 100 MHz, 1 GHz and 3 GHz:\n");
    for (int i = 0; i < 6; i++) {
        printf("%8.0f ohm", rs[i]);
        for (int j = 0; j < 5; j++) {
            double mag, phase;
            z(rs[i], fs[j], &mag, &phase);
            printf("  %6.3f %6.1f", mag / rs[i], tidy(phase));
        }
        printf("\n");
    }
    for (int i = 0; i < 6; i++) {
        double r = rs[i], f_l = r / (2 * PI * L), f_c = 1 / (2 * PI * r * C);
        if (fabs(f_l - f_c) < 1e-9 * f_l)
            printf("%8.0f ohm: both corners at %.1f MHz, and their first effects cancel\n", r, f_l / 1e6);
        else if (f_l < f_c)
            printf("%8.0f ohm: turns inductive from R / (2 pi L) = %.1f MHz\n", r, f_l / 1e6);
        else
            printf("%8.0f ohm: turns capacitive from 1 / (2 pi R C) = %.1f MHz\n", r, f_c / 1e6);
    }
    double r = 22e6, c = 0.5e-12;
    printf("22 Mohm with 0.5 pF across it: the capacitor's reactance falls to a tenth of R at %.1f kHz\n",
           10 / (2 * PI * r * c) / 1e3);
    return 0;
}
