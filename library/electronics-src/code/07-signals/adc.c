/* ADC steps and codes, and the quantisation noise of an ideal converter measured on a sine. */
#include <math.h>
#include <stdio.h>

static const double PI = 3.14159265358979323846;

int main(void)
{
    double vref = 3.3;
    const int widths[] = {8, 10, 12, 16};
    for (int j = 0; j < 4; j++) {
        int bits = widths[j];
        double lsb = vref / (1 << bits);
        printf("%2d bits: %5d steps, LSB %8.4f mV, ideal SNR %5.1f dB\n", bits, 1 << bits, lsb * 1e3,
               6.02 * bits + 1.76);
    }
    double lsb = vref / 4096;
    const double inputs[] = {0.0, 1.0, 1.65, 3.2995};
    for (int j = 0; j < 4; j++) {
        int code = (int)floor(inputs[j] / lsb + 0.5);
        printf("12 bits, %.4f V in: code %4d, reading back %.4f V\n", inputs[j], code, code * lsb);
    }
    const int tests[] = {4, 8, 12};
    for (int j = 0; j < 3; j++) {
        /* Quantise a full-scale sine, then compare the error's power with the signal's. */
        int bits = tests[j], top = (1 << bits) - 1;
        double signal = 0.0, noise = 0.0;
        for (int n = 0; n < 10000; n++) {
            double x = (sin(2 * PI * 0.0123456789 * n) + 1) / 2 * top;
            double error = floor(x + 0.5) - x, centred = x - top / 2.0;
            signal += centred * centred;
            noise += error * error;
        }
        printf("%2d bits on a sine: measured SNR %5.1f dB, 6.02 N + 1.76 = %5.1f dB\n", bits,
               10 * log10(signal / noise), 6.02 * bits + 1.76);
    }
    return 0;
}
