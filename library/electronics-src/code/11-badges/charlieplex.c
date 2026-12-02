/* Charlieplexing: n pins drive n (n - 1) LEDs, one between every ordered pair of pins. Each
   step drives one pin high and one low and leaves the rest floating; the scan lights each LED
   for 1/N of the time, so it needs N times the current to look as bright. */
#include <stdio.h>

int main(void)
{
    int n = 3, step = 0;
    for (int high = 0; high < n; high++)
        for (int low = 0; low < n; low++)
            if (high != low) {
                char pins[3];
                for (int pin = 0; pin < n; pin++)
                    pins[pin] = pin == high ? '1' : pin == low ? '0' : 'z';
                printf("step %d: A B C = %c %c %c, lighting the LED from %c to %c\n", step, pins[0], pins[1], pins[2],
                       "ABC"[high], "ABC"[low]);
                step++;
            }
    printf("pins  LEDs   each lit  peak current for 1 mA average\n");
    const int counts[] = {2, 3, 4, 5, 6, 8, 10};
    for (int k = 0; k < 7; k++) {
        int leds = counts[k] * (counts[k] - 1);
        printf("%4d  %4d  %7.2f%%  %3d mA%s\n", counts[k], leds, 100.0 / leds, leds,
               leds > 20 ? ", more than a pin can give" : "");
    }
    const double supplies[] = {3.3, 5.0, 5.0}, drops[] = {1.8, 1.8, 3.0};
    const char *colours[] = {"red", "red", "blue"};
    for (int k = 0; k < 3; k++)
        printf("%.1f V with %-4s LEDs at %.1f V: two in series need %.1f V, so %s\n", supplies[k], colours[k], drops[k],
               2 * drops[k],
               supplies[k] < 2 * drops[k] ? "the floating pins' paths stay dark" : "two LEDs in series glow faintly");
    return 0;
}
