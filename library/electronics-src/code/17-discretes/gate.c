/* Driving a MOSFET's gate. Switching means delivering the gate charge Qg; the drain voltage swings while
   the gate waits on its Miller plateau, for about Qgd / IG, and the driver spends Qg VDRV a cycle, so it
   draws Qg VDRV f. In a half bridge one switch must be fully off before the other turns on: the dead time
   must exceed the slowest turn-off, delay plus fall, less the quickest turn-on delay. The hardware makes
   two gate signals from one PWM signal, turning each on only once the PWM has held its new level for DEAD
   clocks, so the two are never on together. */
#include <math.h>
#include <stdio.h>

int main(void)
{
    double qg = 40e-9, qgd = 12e-9, vdrv = 10.0, vplat = 4.5, rg = 5.0, f = 200e3;
    double ig = (vdrv - vplat) / rg;
    double t = qgd / ig;
    printf("Qg %.0f nC, Qgd %.0f nC, 10 V through 5 ohm: %.2f A on the plateau, the drain swings in about %.1f ns\n",
           qg * 1e9, qgd * 1e9, ig, t * 1e9);
    printf("the driver draws %.0f mW at 200 kHz\n", qg * vdrv * f * 1000);
    const double vs[] = {24.0, 48.0};
    for (int i = 0; i < 2; i++)
        printf("  switching %.0f V at 10 A: about %.2f W in the transitions, on and off\n", vs[i], vs[i] * 10.0 * t * f);
    double doff = 40e-9, tf = 20e-9, don = 10e-9;
    double need = (doff + tf - don) * 1.3;
    printf("turn-off delay 40 ns, fall 20 ns, turn-on delay 10 ns, 30 %% margin: dead time %.0f ns, %d clocks of 10 ns\n",
           need * 1e9, (int)ceil(need / 10e-9));
    enum { PERIOD = 24, DUTY = 10, DEAD = 3, STEPS = 48 };
    int history[DEAD] = {0}, count = 0, both = 0, gaps = 0;
    char hi_line[STEPS + 1], lo_line[STEPS + 1];
    for (int step = 0; step < STEPS; step++) {
        int pwm = count < DUTY;
        int all_hi = 1, all_lo = 1;
        for (int k = 0; k < DEAD; k++) {
            all_hi &= history[k] == 1;
            all_lo &= history[k] == 0;
        }
        int hi = pwm && all_hi, lo = !pwm && all_lo;
        for (int k = DEAD - 1; k > 0; k--)
            history[k] = history[k - 1];
        history[0] = pwm;
        count = count == PERIOD - 1 ? 0 : count + 1;
        hi_line[step] = hi ? '#' : '.';
        lo_line[step] = lo ? '#' : '.';
        both += hi * lo;
        gaps += (1 - hi) * (1 - lo);
    }
    hi_line[STEPS] = lo_line[STEPS] = '\0';
    printf("two periods of 24 clocks, PWM high for 10, dead time %d clocks:\n", DEAD);
    printf("  high side %s\n", hi_line);
    printf("  low side  %s\n", lo_line);
    printf("  clocks with both on: %d; with both off: %d\n", both, gaps);
    return 0;
}
