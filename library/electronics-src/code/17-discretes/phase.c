/* Phase control. A triac across the mains, fired some time after each zero crossing, conducts for
   the rest of that half cycle and stops when its current falls through zero. Fired at the angle a (0 at
   the crossing, pi at the end of the half cycle), a resistive load gets the fraction
   1 - a / pi + sin(2 a) / (2 pi) of the full power, and the square root of that of the full rms voltage.
   The delay after a crossing is a / (2 pi f). The hardware counts clocks from each zero-crossing pulse
   and gives the triac's gate a short pulse when the count reaches the delay it is set to. */
#include <math.h>
#include <stdio.h>

static const double pi = 3.14159265358979323846;

static double fraction(double a)
{
    return 1 - a / pi + sin(2 * a) / (2 * pi);
}

int main(void)
{
    double volts = 230.0, hz = 50.0, watts = 1000.0;
    printf("a 1000 W heater on 230 V, 50 Hz:\n");
    printf("  angle     delay     power    rms\n");
    for (int degrees = 0; degrees <= 150; degrees += 30) {
        double a = degrees * pi / 180;
        double share = fraction(a);
        printf("  %4d %7.2f ms %7.1f W %6.1f V\n", degrees, a / (2 * pi * hz) * 1000, watts * share, volts * sqrt(share));
    }
    printf("the angle for a given power, found by halving the interval:\n");
    const double wants[] = {0.25, 0.5, 0.75};
    for (int k = 0; k < 3; k++) {
        double lo = 0.0, hi = pi;
        for (int n = 0; n < 60; n++) {
            double mid = (lo + hi) / 2;
            if (fraction(mid) > wants[k])
                lo = mid;
            else
                hi = mid;
        }
        printf("  %3.0f %%: %5.1f degrees, %4.2f ms after the crossing\n", wants[k] * 100, lo * 180 / pi,
               lo / (2 * pi * hz) * 1000);
    }
    enum { HALF = 100, WIDTH = 3, IDLE = 255 };
    const int delays[] = {20, 50, 80};
    int count = IDLE, gate = 0, last = 0;
    printf("a firing counter at 10 kHz, %d clocks to each half cycle, the delay changed each half cycle:\n", HALF);
    for (int clock = 0; clock < 3 * HALF; clock++) {
        int zc = clock % HALF == 0;
        int delay = delays[clock / HALF];
        gate = delay <= count && count < delay + WIDTH;
        count = zc ? 0 : (count != IDLE ? count + 1 : IDLE);
        if (gate && !last) {
            int start = clock % HALF;
            double a = (double)start / HALF * pi;
            printf("  delay %2d: gate pulse %2d clocks after the crossing, %5.1f degrees, %4.1f %% power\n", delay, start,
                   (double)start / HALF * 180, fraction(a) * 100);
        }
        last = gate;
    }
    return 0;
}
