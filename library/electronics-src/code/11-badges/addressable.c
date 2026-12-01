/* Addressable LEDs: the 24 bits of one colour, green first, as the pulses on the data line;
   then frame time, refresh rate and current for strings of different lengths, and the
   brightness a supply allows. */
#include <stdio.h>

int main(void)
{
    int red = 255, green = 128, blue = 0; /* orange */
    long grb = (long)green << 16 | red << 8 | blue;
    char bits[25];
    for (int k = 23; k >= 0; k--)
        bits[23 - k] = (char)('0' + (grb >> k & 1));
    bits[24] = 0;
    printf("orange, red %d, green %d, blue %d, sent green first: %.8s %.8s %.8s\n", red, green, blue, bits, bits + 8,
           bits + 16);
    for (int k = 0; k < 2; k++) {
        double high = bits[k] == '1' ? 0.80 : 0.40; /* us: a long pulse is a 1, a short one a 0 */
        printf("bit %d is a %c: high %.2f us, low %.2f us\n", k, bits[k], high, 1.25 - high);
    }
    printf("each bit takes 1.25 us, so one LED's colour takes %.2f us\n", 24 * 1.25);
    printf("  LEDs  frame (us)  frames/s  white  at 25%%\n");
    const int strings[] = {8, 60, 144, 300};
    for (int k = 0; k < 4; k++) {
        int leds = strings[k], frame = 30 * leds + 50; /* with the 50 us reset at the end */
        printf("%6d  %10.1f  %8.0f  %5.2f A  %5.2f A\n", leds, (double)frame, 1e6 / frame, leds * 0.06,
               leds * 0.06 / 4);
    }
    printf("a 2 A supply runs 60 LEDs at no more than %.1f%% brightness on white\n", 2 / (60 * 0.06) * 100);
    printf("a 5 V LED needs %.1f V for a 1 on its data input: 3.3 V logic is %.1f V short\n", 0.7 * 5, 0.7 * 5 - 3.3);
    return 0;
}
