/* UART timing: bit time and throughput, the baud-rate divisor from a 16 MHz clock and the
   error it leaves, how far a receiver drifts by the stop bit, and the frame for the letter A. */
#include <stdio.h>

int main(void)
{
    double f_clk = 16e6;
    printf("   baud   bit time  bytes/s  divisor  actual baud   error\n");
    const int bauds[] = {9600, 19200, 57600, 115200, 1000000};
    for (int k = 0; k < 5; k++) {
        int baud = bauds[k];
        int divisor = (int)(f_clk / (16 * baud) + 0.5); /* the nearest whole divisor, with 16 samples a bit */
        double actual = f_clk / (16 * divisor), error = (actual - baud) / baud * 100;
        printf("%7d %7.2f us  %7.0f  %7d  %11.1f  %5.2f%%\n", baud, 1e6 / baud, baud / 10.0, divisor, actual, error);
    }
    const double errors[] = {0.16, 2.0, 3.55};
    for (int k = 0; k < 3; k++)
        printf("%.2f%% off: by the middle of the stop bit the receiver samples %.3f bits from where it should\n",
               errors[k], 9.5 * errors[k] / 100);
    printf("at %.2f%% the sample leaves the stop bit altogether; edge detection and noise use up much of that\n",
           0.5 / 9.5 * 100);
    int bits[10];
    bits[0] = 0; /* start, D0 to D7, stop */
    for (int k = 0; k < 8; k++)
        bits[k + 1] = (0x41 >> k) & 1;
    bits[9] = 1;
    printf("0x41, the letter A, in 8N1 as sent: %d ", bits[0]);
    for (int k = 1; k <= 8; k++)
        printf("%d", bits[k]);
    printf(" %d, %.1f us at 115200 baud\n", bits[9], 10.0 / 115200 * 1e6);
    return 0;
}
