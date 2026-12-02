/* I2C pull-ups: the smallest resistor a driver can pull low and the largest that still rises in
   time, for each mode and bus capacitance; pull-ups in parallel; and the wired AND of
   open-drain outputs. */
#include <math.h>
#include <stdio.h>

int main(void)
{
    printf("0.8473 is ln(0.7 / 0.3) = %.4f: rising from 30%% to 70%% takes R C ln(0.7 / 0.3)\n", log(0.7 / 0.3));
    double vdd = 3.3, vol = 0.4;
    const char *names[] = {"standard", "fast", "fast-mode plus"};
    const double rise[] = {1000e-9, 300e-9, 120e-9}, sink[] = {0.003, 0.003, 0.020};
    const double buses[] = {50e-12, 100e-12, 200e-12, 400e-12};
    for (int m = 0; m < 3; m++) {
        double r_min = (vdd - vol) / sink[m];
        for (int k = 0; k < 4; k++) {
            double r_max = rise[m] / (0.8473 * buses[k]);
            printf("%-14s %3.0f pF: R from %4.0f to %5.0f ohms, %s\n", names[m], buses[k] * 1e12, r_min, r_max,
                   r_max >= r_min ? "works" : "too much capacitance");
        }
    }
    double r_min = (vdd - vol) / 0.003;
    const char *words[] = {"three boards with 4.7k each", "and a 2.2k on the main board"};
    const double conductance[] = {3.0 / 4700, 3.0 / 4700 + 1.0 / 2200};
    for (int k = 0; k < 2; k++) {
        double r = 1 / conductance[k];
        printf("%s: %4.0f ohms in parallel, %s for fast mode\n", words[k], r, r >= r_min ? "fine" : "too strong");
    }
    printf("open drain: each output pulls low or lets go, and the pull-up raises the line\n");
    for (int a = 0; a <= 1; a++)
        for (int b = 0; b <= 1; b++) /* 1: lets go */
            printf("  A %s, B %s: line %d\n", a ? "lets go  " : "pulls low", b ? "lets go  " : "pulls low", a & b);
    return 0;
}
