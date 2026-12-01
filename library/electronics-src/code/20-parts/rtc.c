/* Clock error. A clock whose crystal is off by e parts per million gains or loses e microseconds every second:
   20 ppm is 1.7 seconds a day and ten minutes a year. A 32.768 kHz tuning-fork crystal runs fastest at its
   turnover temperature, about 25 C, and slower on either side along a parabola, 0.034 ppm per degree squared. A
   real-time clock can be trimmed digitally: in a window of 64 seconds, 2^21 cycles, a calibration value n makes
   n of the seconds one cycle shorter, speeding the clock by n / 2^21, about 0.477 ppm a step. The Verilog module
   is that divider; its testbench runs a copy scaled down to 16 cycles a second and 8-second windows. */
#include <stdio.h>

int main(void)
{
    static const int ppms[] = {1, 5, 10, 20, 50, 100}, temps[] = {-20, -10, 0, 10, 25, 40, 60, 85};
    static const double slows[] = {3.0, 8.3, 21.25, 29.0};
    int i, n, div = 16, win = 8, trim = 3, count = 0, sec = 0, cycles = 0, last, nlen = 0, total = 0;
    int lengths[64];
    double day, slow, step = 1e6 / 2097152;
    printf("  error ppm   s per day   s per 30 days   min per year\n");
    for (i = 0; i < 6; i++) {
        day = ppms[i] * 0.0864;
        printf("%11d%12.3f%16.2f%15.2f\n", ppms[i], day, day * 30, day * 365 / 60);
    }
    printf("a 32.768 kHz tuning fork, turnover 25 C, 0.034 ppm per C squared\n");
    printf("  temperature C   slow by ppm   s per day\n");
    for (i = 0; i < 8; i++) {
        slow = 0.034 * (temps[i] - 25) * (temps[i] - 25);
        printf("%15d%14.2f%12.2f\n", temps[i], slow, slow * 0.0864);
    }
    printf("digital trim, n of every 64 seconds one cycle short: %.4f ppm a step\n", step);
    printf("  slow by ppm    n   left ppm\n");
    for (i = 0; i < 4; i++) {
        n = (int)(slows[i] / step + 0.5);
        printf("%13.2f%5d%11.3f\n", slows[i], n, slows[i] - n * step);
    }
    for (i = 0; i < 2 * div * win; i++) {
        cycles++;
        last = sec < trim ? div - 2 : div - 1;
        if (count == last) {
            count = 0;
            sec = sec == win - 1 ? 0 : sec + 1;
            lengths[nlen++] = cycles;
            cycles = 0;
        } else
            count++;
    }
    printf("scaled down: %d cycles a second, %d-second windows, trim %d\n", div, win, trim);
    printf("  second lengths:");
    for (i = 0; i < nlen; i++)
        printf(" %d", lengths[i]);
    for (i = 0; i < win; i++)
        total += lengths[i];
    printf("\n  cycles per window: %d instead of %d\n", total, div * win);
    return 0;
}
