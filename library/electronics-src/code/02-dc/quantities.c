/* Charge, current, voltage, power and energy, and how long a battery lasts. */
#include <stdio.h>

static const double ELECTRON = 1.602176634e-19; /* charge on one electron, in coulombs */

/* E = Q V, with the charge in ampere-hours. */
static double energy_wh(double capacity_mah, double volts) { return capacity_mah / 1000 * volts; }

/* t = Q / I_avg. */
static double runtime_h(double capacity_mah, double current_ma) { return capacity_mah / current_ma; }

int main(void)
{
    const struct { int mah; double volts; int loads[3]; } cells[] = {{2000, 3.7, {200, 50, 10}}, {220, 3.0, {10, 2, 1}}};
    double amps = 0.001, coulombs = 2.0, volts = 5.0, watts = volts * 0.2;

    printf("1 mA is %.3f x 10^15 electrons a second\n", amps / ELECTRON / 1e15);
    printf("%.0f C lifted through %.0f V gains %.0f J\n", coulombs, volts, coulombs * volts);
    printf("5 V at 200 mA is %.2f W; for an hour that is %.0f J, or %.2f Wh\n", watts, watts * 3600, watts);
    for (int i = 0; i < 2; i++) {
        printf("%d mAh at %.1f V holds %.2f Wh\n", cells[i].mah, cells[i].volts, energy_wh(cells[i].mah, cells[i].volts));
        for (int k = 0; k < 3; k++)
            printf("  at %d mA it lasts about %.1f h\n", cells[i].loads[k], runtime_h(cells[i].mah, cells[i].loads[k]));
    }
    return 0;
}
