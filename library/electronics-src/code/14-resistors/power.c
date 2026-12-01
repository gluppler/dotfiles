/* Power, derating and the voltage limit for thick-film chip resistors. Full power is allowed up to
   70 C around the part, falling in a straight line to nothing at 155 C. Above the critical
   resistance V^2 / P the working-voltage limit is reached before the power limit. Then five loads at
   85 C, each given the smallest size that runs it at no more than half its derated power. */
#include <stdio.h>

static const char *NAMES[5] = {"0402", "0603", "0805", "1206", "2512"};
static const double RATED[5] = {0.0625, 0.1, 0.125, 0.25, 1.0};
static const int VMAX[5] = {50, 75, 150, 200, 200};
static const double KNEE = 70.0, ZERO = 155.0; /* C: full power up to KNEE, none at ZERO */

/* The fraction of rated power allowed at ambient temperature t. */
static double derate(double t)
{
    if (t <= KNEE)
        return 1.0;
    if (t >= ZERO)
        return 0.0;
    return (ZERO - t) / (ZERO - KNEE);
}

int main(void)
{
    printf("size  rated W  max V  critical R   allowed W at 85 C, 125 C\n");
    for (int i = 0; i < 5; i++)
        printf("%s  %7.4f  %5d  %6.2f kohm   %7.4f, %7.4f\n", NAMES[i], RATED[i], VMAX[i],
               (double)VMAX[i] * VMAX[i] / RATED[i] / 1e3, RATED[i] * derate(85), RATED[i] * derate(125));
    double ambient = 85.0;
    const double volts[] = {3.3, 5.0, 12.0, 24.0, 100.0, 400.0};
    const double ohms[] = {10e3, 330.0, 1e3, 2.2e3, 220e3, 10e6};
    for (int k = 0; k < 6; k++) {
        double watts = volts[k] * volts[k] / ohms[k];
        int choice = -1;
        for (int i = 0; i < 5 && choice < 0; i++)
            if (watts <= 0.5 * RATED[i] * derate(ambient) && volts[k] <= VMAX[i]) {
                choice = i;
                printf("%5.1f V across %10.1f ohm: %.4f W -> %s, allowed %.4f W and %d V\n", volts[k], ohms[k], watts,
                       NAMES[i], RATED[i] * derate(ambient), VMAX[i]);
            }
        if (choice < 0)
            printf("%5.1f V across %10.1f ohm: %.4f W, but %.0f V is over every size's limit: use several in series "
                   "or a high-voltage part\n",
                   volts[k], ohms[k], watts, volts[k]);
    }
    return 0;
}
