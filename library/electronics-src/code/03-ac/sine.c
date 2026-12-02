/* A sine wave's numbers, and RMS found by averaging the square over one period. */
#include <math.h>
#include <stdio.h>

static const double PI = 3.14159265358979323846;

/* One period of a wave of peak 1, at x from 0 to 1. */
static double wave(int kind, double x)
{
    if (kind == 0)
        return sin(2 * PI * x);
    if (kind == 1)
        return x < 0.5 ? 1.0 : -1.0;
    return x < 0.5 ? 4 * x - 1 : 3 - 4 * x;
}

/* The square root of the mean of v^2, by the midpoint rule. */
static double rms(int kind, int samples)
{
    double total = 0.0;
    for (int k = 0; k < samples; k++) {
        double x = wave(kind, (k + 0.5) / samples);
        total += x * x;
    }
    return sqrt(total / samples);
}

int main(void)
{
    double v_rms = 230.0, f = 50.0, v_p = v_rms * sqrt(2), phase = 30.0;
    printf("mains, %.0f V RMS at %.0f Hz: V_p %.1f V, V_pp %.1f V, omega %.2f rad/s, T %.0f ms\n", v_rms, f, v_p,
           2 * v_p, 2 * PI * f, 1 / f * 1e3);
    const double times[] = {0.0, 2.5e-3, 5e-3, 10e-3};
    for (int k = 0; k < 4; k++)
        printf("  with a %.0f deg phase, at %.1f ms: %.1f V\n", phase, times[k] * 1e3,
               v_p * sin(2 * PI * f * times[k] + phase * PI / 180));
    const char *names[] = {"sine", "square", "triangle"};
    const double exact[] = {1 / sqrt(2), 1.0, 1 / sqrt(3)};
    for (int kind = 0; kind < 3; kind++)
        printf("RMS of a %s of peak 1: %.6f from 1000 samples, exactly %.6f\n", names[kind], rms(kind, 1000),
               exact[kind]);
    return 0;
}
