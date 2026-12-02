/* A multiplexed seven-segment display. Segments a to g of every digit are wired in parallel and each digit has
   its own common pin; the driver lights one digit at a time, fast enough that the eye sees them all. Each digit is
   lit for 1/N of the time, so for the same apparent brightness its segments need N times the average current, the
   resistor is set for that peak, and a digit's common pin carries up to eight segments' peak at once. The Verilog
   modules are the hardware: a decoder from four bits to segments, and a scanner that steps through four digits. */
#include <stdio.h>

static const int SEG[16] = {0x3F, 0x06, 0x5B, 0x4F, 0x66, 0x6D, 0x7D, 0x07, 0x7F, 0x6F, 0x77, 0x7C, 0x39, 0x5E,
                            0x79, 0x71};

int main(void)
{
    static const int ns[] = {1, 2, 4, 8};
    int v, k, d, s, value = 0x2026;
    double peak;
    printf("  value   gfedcba   segments lit\n");
    for (v = 0; v < 16; v++) {
        s = SEG[v];
        printf("%7X   ", v);
        for (k = 6; k >= 0; k--)
            putchar(s >> k & 1 ? '1' : '0');
        printf("   ");
        for (k = 0; k < 7; k++)
            if (s >> k & 1)
                putchar("abcdefg"[k]);
        putchar('\n');
    }
    printf("the scanner showing %04X:\n", value);
    printf("  ");
    for (d = 0; d < 4; d++)
        printf(" %c  ", SEG[value >> (12 - 4 * d) & 15] & 1 ? '_' : ' ');
    printf("\n  ");
    for (d = 0; d < 4; d++) {
        s = SEG[value >> (12 - 4 * d) & 15];
        printf("%c%c%c ", s & 32 ? '|' : ' ', s & 64 ? '_' : ' ', s & 2 ? '|' : ' ');
    }
    printf("\n  ");
    for (d = 0; d < 4; d++) {
        s = SEG[value >> (12 - 4 * d) & 15];
        printf("%c%c%c ", s & 16 ? '|' : ' ', s & 8 ? '_' : ' ', s & 4 ? '|' : ' ');
    }
    printf("\nscanned at 100 Hz, 1.5 mA average a segment, 5 V, red LEDs of 2.0 V, 0.5 V lost in the drivers\n");
    printf("  digits   on-time ms   peak mA   resistor ohm   common pin mA\n");
    for (k = 0; k < 4; k++) {
        peak = 1.5 * ns[k];
        printf("%8d%13.2f%10.1f%15.0f%16.0f\n", ns[k], 10.0 / ns[k], peak, 2.5 / (peak / 1000), 8 * peak);
    }
    return 0;
}
