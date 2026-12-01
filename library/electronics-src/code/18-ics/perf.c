/* How long a program takes: t = N CPI / f, the instruction count times the average clock cycles per
   instruction over the clock frequency. The average CPI is each class's CPI weighted by its share of the
   instructions. Amdahl's law: speeding up a fraction p of the work s times speeds up the whole only
   1 / ((1 - p) + p / s), never more than 1 / (1 - p) however many cores share the work. */
#include <stdio.h>

int main(void)
{
    const char *names[] = {"ALU", "load and store", "branch", "multiply and divide"};
    const double shares[] = {0.50, 0.30, 0.15, 0.05}, cpis[] = {1.0, 1.5, 2.0, 4.0};
    double cpi = 0.0;
    for (int i = 0; i < 4; i++)
        cpi += shares[i] * cpis[i];
    printf("average CPI of the mix: %.2f\n", cpi);
    for (int i = 0; i < 4; i++)
        printf("  %s: %.0f %% of instructions, %.1f %% of the cycles\n", names[i], shares[i] * 100,
               shares[i] * cpis[i] / cpi * 100);
    const double n = 2.0e9;
    const char *cores[] = {"core A at 1.5 GHz", "core B at 2.0 GHz, CPI 1.9", "core C at 1.2 GHz, CPI 1.1"};
    const double freqs[] = {1.5e9, 2.0e9, 1.2e9}, ccpi[] = {cpi, 1.9, 1.1};
    for (int i = 0; i < 3; i++)
        printf("2 billion instructions on %s: %.3f s\n", cores[i], n * ccpi[i] / freqs[i]);
    printf("Amdahl's law, speed-up on n cores when a fraction p runs in parallel:\n");
    printf("     p       2       4       8      16      64    1024   limit\n");
    const double ps[] = {0.50, 0.90, 0.95, 0.99};
    const int counts[] = {2, 4, 8, 16, 64, 1024};
    for (int i = 0; i < 4; i++) {
        double p = ps[i];
        printf("  %.2f", p);
        for (int j = 0; j < 6; j++)
            printf(" %7.2f", 1 / ((1 - p) + p / counts[j]));
        printf(" %7.1f\n", 1 / (1 - p));
    }
    printf("a loop taking 60 %% of the time made 10 times faster: %.2f times faster overall\n", 1 / (0.4 + 0.6 / 10));
    return 0;
}
