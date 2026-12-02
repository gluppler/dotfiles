/* Dividing a clock by N with a 50 % duty cycle. A counter runs 0 to N - 1 on rising edges, and a flip-flop a
   is high while the counter is below (N + 1) / 2. For even N that is half the cycles and a is the output. For
   odd N, a is high half a clock too long, so a second flip-flop b copies a on falling edges and the output is
   a AND b, which trims the extra half clock. The model steps through rising and falling edges in turn, as the
   Verilog module oddiv does in hardware. */
#include <stdio.h>

#define STEPS 30

static void run(int divide, int clk[], int out[])
{
    int count = 0, a = 1, b = 0;
    for (int h = 0; h < STEPS; h++) {
        if (h % 2 == 0) {
            count = count == divide - 1 ? 0 : count + 1;
            a = count < (divide + 1) / 2 ? 1 : 0;
        } else {
            b = a;
        }
        clk[h] = 1 - h % 2;
        out[h] = divide % 2 ? a & b : a;
    }
}

int main(void)
{
    int clk[STEPS], out[STEPS];
    run(2, clk, out);
    printf("clock      ");
    for (int h = 0; h < STEPS; h++)
        putchar(clk[h] ? '#' : '.');
    putchar('\n');
    const int divides[] = {2, 3, 5};
    for (int i = 0; i < 3; i++) {
        int divide = divides[i], high = 0;
        run(divide, clk, out);
        printf("divide %d   ", divide);
        for (int h = 0; h < STEPS; h++)
            putchar(out[h] ? '#' : '.');
        for (int h = STEPS - 2 * divide; h < STEPS; h++)
            high += out[h];
        printf("  high %d of %d half clocks, the last period\n", high, 2 * divide);
    }
    return 0;
}
