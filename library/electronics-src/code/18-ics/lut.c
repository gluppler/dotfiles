/* A lookup table is a tiny memory: a 4-input LUT holds 16 bits, and the inputs a3 a2 a1 a0 choose one of them,
   so it makes any function of four inputs. The 16 bits, its INIT value, are the function's truth table, bit i
   being the output for input i. A wider function needs a tree of LUTs: an n-input AND needs
   ceil((n - 1) / 3) of them, since each LUT4 merges four signals into one. The Verilog module lut4 is the
   hardware: a 16-to-1 multiplexer reading the INIT bits. */
#include <stdio.h>

static int fn(int k, int a)
{
    switch (k) {
    case 0:
        return a == 15 ? 1 : 0;
    case 1:
        return (a ^ a >> 1 ^ a >> 2 ^ a >> 3) & 1;
    case 2:
        return (a & 1) + (a >> 1 & 1) + (a >> 2 & 1) >= 2 ? 1 : 0;
    default:
        return a >> 2 & 1 ? a >> 1 & 1 : a & 1;
    }
}

int main(void)
{
    const char *names[] = {"AND4", "XOR4", "MAJ3", "MUX2"};
    unsigned inits[4];
    for (int k = 0; k < 4; k++) {
        unsigned init = 0;
        for (int a = 0; a < 16; a++)
            init |= (unsigned)fn(k, a) << a;
        inits[k] = init;
        printf("%s: INIT 16'h%04x\n", names[k], init);
    }
    printf("a3a2a1a0  AND4 XOR4 MAJ3 MUX2\n");
    for (int a = 0; a < 16; a++) {
        printf("  %d%d%d%d   ", a >> 3 & 1, a >> 2 & 1, a >> 1 & 1, a & 1);
        for (int k = 0; k < 4; k++)
            printf("%5u", inits[k] >> a & 1);
        printf("\n");
    }
    const int widths[] = {4, 8, 16, 32, 64};
    for (int i = 0; i < 5; i++)
        printf("LUT4s for an AND of %d inputs: %d\n", widths[i], (widths[i] - 1 + 2) / 3);
    return 0;
}
