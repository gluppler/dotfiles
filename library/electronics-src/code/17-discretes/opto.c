/* An optocoupler: an LED shining on a phototransistor across an insulating gap. The output current is
   the LED current times the current transfer ratio, IC = CTR IF, and CTR varies widely from part to part,
   falls as the LED ages and changes with temperature, so a design must work at the lowest. The pull-up
   must be large enough that this lowest current still pulls the output low: RL >= (VCC - VOL) / (CTR IF).
   A larger pull-up makes the phototransistor slower, so the speed is set by the datasheet's times at it. */
#include <stdio.h>

static const double E24[] = {1.0, 1.1, 1.2, 1.3, 1.5, 1.6, 1.8, 2.0, 2.2, 2.4, 2.7, 3.0,
                                3.3, 3.6, 3.9, 4.3, 4.7, 5.1, 5.6, 6.2, 6.8, 7.5, 8.2, 9.1};

/* The smallest E24 value not below x. */
static double above(double x)
{
    double d = 1.0;
    while (d * 10 <= x)
        d *= 10;
    for (int i = 0; i < 24; i++)
        if (E24[i] * d >= x)
            return E24[i] * d;
    return 10 * d;
}

int main(void)
{
    double vgpio = 3.3, vf = 1.2, want = 0.005;
    double rled = above((vgpio - vf) / want);
    double iled = (vgpio - vf) / rled;
    printf("LED from a 3.3 V pin at 5 mA: %.0f ohm, giving %.2f mA\n", rled, iled * 1000);
    double ctr = 0.5, ageing = 0.7, hot = 0.8;
    double worst = ctr * ageing * hot;
    double ic = worst * iled;
    printf("CTR at least %.0f %%, kept to %.0f %% by an aged LED and %.0f %% when hot: %.0f %%, %.2f mA\n", ctr * 100,
           ageing * 100, hot * 100, worst * 100, ic * 1000);
    double vcc = 5.0, vol = 0.4;
    double rl = above((vcc - vol) / ic);
    printf("pull-up to 5 V for 0.4 V low: at least %.0f ohm, use %.0f\n", (vcc - vol) / ic, rl);
    double ton = 10e-6, toff = 25e-6;
    printf("turning on in %.0f us and off in %.0f us at that load: about %.1f kbit/s at most\n", ton * 1e6, toff * 1e6,
           1 / (ton + toff) / 1000);
    return 0;
}
