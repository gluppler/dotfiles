/* PWM from a timer: the counter top for a frequency, the compare value for a duty cycle,
   the average it delivers, and the RC filter that smooths it into a voltage. */
#include <stdio.h>

static const double PI = 3.14159265358979323846;

int main(void)
{
    double f_clk = 16e6, f_pwm = 20e3, supply = 3.3;
    int top = (int)(f_clk / f_pwm) - 1; /* the counter runs from 0 to top, then starts again */
    printf("%.0f MHz clock, %.0f kHz PWM: count 0 to %d, %d counts a period\n", f_clk / 1e6, f_pwm / 1e3, top, top + 1);
    const double duties[] = {0.10, 0.25, 0.50, 0.90};
    for (int k = 0; k < 4; k++) {
        int compare = (int)(duties[k] * (top + 1) + 0.5), high = 0;
        for (int count = 0; count <= top; count++) /* one period: the pin is high while count < compare */
            high += count < compare ? 1 : 0;
        printf("  D = %2.0f%%: compare %3d, high for %3d of %d counts, average %.3f V\n", duties[k] * 100, compare,
               high, top + 1, supply * high / (top + 1));
    }
    printf("an 8-bit timer with a prescaler of 64: %.1f Hz\n", f_clk / (64 * 256));
    double r = 10e3, c = 1e-6;
    const double freqs[] = {1e3, 20e3};
    for (int k = 0; k < 2; k++) /* ripple of the filtered 50% PWM, valid while RC is much longer than a period */
        printf("RC filter 10k and 1 uF, cutoff %.1f Hz: at %2.0f kHz the ripple is about %7.3f mV\n",
               1 / (2 * PI * r * c), freqs[k] / 1e3, supply * 0.25 / (freqs[k] * r * c) * 1e3);
    return 0;
}
