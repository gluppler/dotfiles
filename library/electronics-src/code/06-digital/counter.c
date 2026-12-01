/* A binary counter as a frequency divider, timed the way a logic analyser would,
   and a shift register taking in a byte one bit per clock. */
#include <stdio.h>

static void bits8(int x, char *out)
{
    for (int i = 0; i < 8; i++)
        out[i] = x >> (7 - i) & 1 ? '1' : '0';
    out[8] = 0;
}

int main(void)
{
    double period = 62.5, first[8], second[8]; /* ns: a 16 MHz clock */
    int count = 0;
    for (int bit = 0; bit < 8; bit++)
        first[bit] = second[bit] = -1.0;
    for (int k = 1; k <= 512; k++) { /* clock edges at k * period */
        int last = count;
        count = (count + 1) % 256;
        for (int bit = 0; bit < 8; bit++) {
            if (!(last >> bit & 1) && (count >> bit & 1)) { /* this output rose */
                if (first[bit] < 0)
                    first[bit] = k * period;
                else if (second[bit] < 0)
                    second[bit] = k * period;
            }
        }
    }
    for (int bit = 0; bit < 8; bit++)
        printf("Q%d: measured %8.3f kHz, f_clk / 2^%d = %8.3f kHz\n", bit, 1e6 / (second[bit] - first[bit]), bit + 1,
               16e6 / (1 << (bit + 1)) / 1e3);
    int shift = 0, byte = 0xB2; /* 10110010 */
    char out[9];
    for (int k = 0; k < 8; k++) {
        int in = byte >> (7 - k) & 1; /* most significant bit first */
        shift = (shift << 1 | in) & 255;
        bits8(shift, out);
        printf("clock %d: in %d, outputs %s\n", k + 1, in, out);
    }
    return 0;
}
