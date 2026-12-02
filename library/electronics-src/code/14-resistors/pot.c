/* Potentiometers. A linear pot loaded by R_L gives x / (1 + x (1 - x) R_pot / R_L) of its input
   instead of x. An audio (A) taper follows r(x) = (81^x - 1) / 80, a tenth at half travel. A digital
   pot is a counter driving switches along a string of resistors: here an 8-bit one with an up/down
   interface, starting at mid-scale and stopping at its ends, 10 kohm end to end, 75 ohm of wiper. */
#include <math.h>
#include <stdio.h>

int main(void)
{
    double rp = 10e3;
    const double loads[] = {10e3, 100e3}, xs[] = {0.25, 0.5, 0.75};
    for (int i = 0; i < 2; i++) {
        printf("10 kohm linear pot into %.0f kohm:\n", loads[i] / 1e3);
        for (int j = 0; j < 3; j++) {
            double x = xs[j], out = x / (1 + x * (1 - x) * rp / loads[i]);
            printf("  at %.2f of its travel: %.4f of the input instead of %.4f, %.1f%%\n", x, out, x, (out - x) / x * 100);
        }
    }
    printf("audio taper, r(x) = (81^x - 1) / 80:\n");
    for (int k = 0; k < 5; k++) {
        double x = k / 4.0, r = (pow(81, x) - 1) / 80;
        if (r == 0)
            printf("  at %.2f of its travel: 0, off\n", x);
        else
            printf("  at %.2f of its travel: %.4f of the input, %.2f dB\n", x, r, 20 * log10(r));
    }
    double ends = 10e3, wiper = 75.0;
    int steps = 256, code = steps / 2;
    printf("digital pot, %d steps: from reset the code is %d\n", steps, code);
    const int ups[] = {0, 1, 1, 0, 1}, counts[] = {74, 10, 250, 300, 128};
    for (int i = 0; i < 5; i++) {
        for (int n = 0; n < counts[i]; n++) {
            if (ups[i] && code < steps - 1)
                code++;
            else if (!ups[i] && code > 0)
                code--;
        }
        printf("  %-4s %3d pulses: code %3d, wiper to B %8.1f ohm, wiper to A %8.1f ohm\n", ups[i] ? "up" : "down",
               counts[i], code, (double)code / steps * ends + wiper, (double)(steps - code) / steps * ends + wiper);
    }
    return 0;
}
