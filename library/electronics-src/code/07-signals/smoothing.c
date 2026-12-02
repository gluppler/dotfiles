/* Smoothing noisy readings: an 8-sample moving average and an exponential moving average
   with alpha = 1/8, both in integers as firmware does them. */
#include <math.h>
#include <stdio.h>

static const double PI = 3.14159265358979323846;

int main(void)
{
    unsigned long long seed = 1;
    int ring[8], total = 8000; /* both start settled at the resting level, 1000 */
    int avg8 = 8 * 1000;       /* eight times the exponential average */
    long errors[3] = {0, 0, 0};
    for (int k = 0; k < 8; k++)
        ring[k] = 1000;
    printf(" n   raw  mean8   ema8\n");
    for (int n = 0; n < 48; n++) {
        seed = (seed * 1103515245ULL + 12345ULL) % 2147483648ULL;
        int x = (n < 16 ? 1000 : 2000) + (int)((seed >> 16) % 129) - 64; /* a step, plus noise of up to 64 */
        total += x - ring[n % 8]; /* a running sum: add the newest, drop the oldest */
        ring[n % 8] = x;
        int mean = total >> 3;
        avg8 += x - (avg8 >> 3); /* y += (x - y) / 8, kept scaled up by 8 so no step is lost */
        int ema = avg8 >> 3;
        if (n % 4 == 3)
            printf("%2d  %4d   %4d   %4d\n", n, x, mean, ema);
        if (n >= 32) {
            int v[3] = {x, mean, ema};
            for (int k = 0; k < 3; k++)
                errors[k] += (long)(v[k] - 2000) * (v[k] - 2000);
        }
    }
    printf("RMS error over the last 16 readings: raw %.1f, moving average %.1f, exponential %.1f\n",
           sqrt(errors[0] / 16.0), sqrt(errors[1] / 16.0), sqrt(errors[2] / 16.0));
    double dt = 1e-3;
    printf("alpha = dt / (RC + dt) = 1/8 is RC = 7 dt: at 1 kHz sampling, %.0f ms, a cutoff of %.1f Hz\n",
           7 * dt * 1e3, 1 / (2 * PI * 7 * dt));
    return 0;
}
