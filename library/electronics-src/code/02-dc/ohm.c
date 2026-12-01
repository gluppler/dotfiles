/* Ohm's law, the power a resistor turns into heat, and the resistance of a conductor. */
#include <stdio.h>

static const double PI = 3.14159265358979323846;
static const double RHO_COPPER = 1.68e-8; /* resistivity of copper, ohm metres */

/* Current, conductance and power for a voltage across a resistance. */
static double ohm(double volts, double ohms, double *siemens, double *watts)
{
    double amps = volts / ohms;
    *siemens = 1 / ohms;
    *watts = volts * amps;
    return amps;
}

/* R = rho L / A. */
static double conductor(double rho, double length, double area) { return rho * length / area; }

int main(void)
{
    const double cases[][3] = {{5.0, 220.0, 0.25}, {3.3, 1000.0, 0.125}, {12.0, 4.7, 0.25}};
    for (int k = 0; k < 3; k++) {
        double volts = cases[k][0], ohms = cases[k][1], rating = cases[k][2], siemens, watts;
        double amps = ohm(volts, ohms, &siemens, &watts);
        printf("%.1f V across %.1f ohm: %.2f mA, G %.3f mS, %.1f mW, %s for a %.3f W part\n", volts, ohms,
               amps * 1e3, siemens * 1e3, watts * 1e3, watts < rating ? "fine" : "too much", rating);
    }
    double amps = 0.5, ohms = 10.0, volts = amps * ohms;
    printf("%.1f A in %.0f ohm: V I %.3f W, I^2 R %.3f W, V^2 / R %.3f W\n", amps, ohms, volts * amps,
           amps * amps * ohms, volts * volts / ohms);
    double radius = 0.1e-3;
    const char *names[] = {"1 m of 0.5 mm^2 wire", "1 m of 0.2 mm diameter wire",
                           "10 cm trace, 0.25 mm wide and 35 um thick"};
    double lengths[] = {1.0, 1.0, 0.1}, areas[] = {0.5e-6, PI * radius * radius, 0.25e-3 * 35e-6};
    for (int k = 0; k < 3; k++)
        printf("%s: %.1f mohm\n", names[k], conductor(RHO_COPPER, lengths[k], areas[k]) * 1e3);
    return 0;
}
