/* Controlled impedance: microstrip impedance by IPC-2141, the width for 50 ohms, the effective
   permittivity, how fast a signal travels, and how long a track can be before it must be
   treated as a transmission line. */
#include <math.h>
#include <stdio.h>

static const double ER = 4.3, T = 0.035; /* FR-4 and 1 oz copper, mm */

static double impedance(double w, double h) { return 87 / sqrt(ER + 1.41) * log(5.98 * h / (0.8 * w + T)); }

static double width_for(double ohms, double h) { return (5.98 * h * exp(-ohms * sqrt(ER + 1.41) / 87) - T) / 0.8; }

static double effective(double w, double h) { return (ER + 1) / 2 + (ER - 1) / 2 / sqrt(1 + 12 * h / w); }

int main(void)
{
    double h = 0.2; /* mm of prepreg to the plane below */
    const double widths[] = {0.1, 0.2, 0.3, 0.38};
    for (int k = 0; k < 4; k++)
        printf("w %.2f mm over h %.1f mm, w/h %.2f: Z0 = %6.2f ohm\n", widths[k], h, widths[k] / h,
               impedance(widths[k], h));
    double w50 = width_for(50, h);
    printf("50 ohm needs %.4f mm; back through the formula: %.4f ohm\n", w50, impedance(w50, h));
    printf("on a 1.6 mm two-layer board it needs %.3f mm\n", width_for(50, 1.6));
    double e = effective(w50, h);
    double speed = 299.792458 / sqrt(e); /* mm per ns */
    double inner = 299.792458 / sqrt(ER);
    printf("effective permittivity %.4f: %.1f mm/ns on the surface, %.1f mm/ns inside the board\n", e, speed, inner);
    printf("100 mm of the 50 ohm track delays a signal %.4f ns\n", 100 / speed);
    const double rises[] = {5.0, 1.0, 0.5, 0.1};
    for (int k = 0; k < 4; k++)
        printf("rise time %3.1f ns: a transmission line beyond %6.1f mm, a sixth of the rise time\n", rises[k],
               speed * rises[k] / 6);
    return 0;
}
