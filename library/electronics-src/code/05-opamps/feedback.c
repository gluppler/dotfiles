/* Open-loop gain, what negative feedback makes of it, and the limits set by bandwidth and slew rate. */
#include <math.h>
#include <stdio.h>

static const double PI = 3.14159265358979323846;

int main(void)
{
    double a = 100000.0, rail = 12.0;
    const double diffs[] = {1e-6, 10e-6, 100e-6, 1e-3};
    for (int k = 0; k < 4; k++) {
        double out = a * diffs[k];
        printf("open loop, inputs %4.0f uV apart: A (v+ - v-) = %5.1f V, the output reaches %4.1f V\n", diffs[k] * 1e6,
               out, out < rail ? out : rail);
    }
    double beta = 0.01;
    const double gains[] = {1e3, 1e4, 1e5, 1e6};
    for (int k = 0; k < 4; k++) {
        double gain = gains[k] / (1 + gains[k] * beta);
        printf("A %7.0f with beta %.2f: closed-loop gain %.3f, %.3f%% short of 1 / beta\n", gains[k], beta, gain,
               (1 / beta - gain) * beta * 100);
    }
    double gbw = 1e6;
    const double closed[] = {1.0, 10.0, 100.0, 1000.0};
    for (int k = 0; k < 4; k++)
        printf("GBW 1 MHz at a gain of %4.0f: bandwidth %7.1f kHz\n", closed[k], gbw / closed[k] / 1e3);
    double v_p = 5.0;
    const char *names[] = {"LM358", "MCP6002", "NE5532", "TL072"};
    const double slews[] = {0.3e6, 0.6e6, 9e6, 13e6};
    for (int k = 0; k < 4; k++)
        printf("%-8s at %4.1f V/us: a %.0f V peak sine is full size up to %6.1f kHz\n", names[k], slews[k] / 1e6, v_p,
               slews[k] / (2 * PI * v_p) / 1e3);
    return 0;
}
