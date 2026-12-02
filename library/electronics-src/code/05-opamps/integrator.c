/* An integrator fed a square wave, stepped through time, and a differentiator that undoes it. */
#include <math.h>
#include <stdio.h>

/* Rounding can leave a remainder such as -4e-15 where the answer is zero; show it as zero. */
static double tidy(double x) { return fabs(x) < 1e-9 ? 0.0 : x; }

int main(void)
{
    double r = 10e3, c = 100e-9, dt = 10e-6, rc = r * c, out = 0.0;
    printf("RC %.0f ms; input +1 V for 2 ms, then -1 V for 2 ms; steps of %.0f us\n", rc * 1e3, dt * 1e6);
    for (int k = 1; k <= 400; k++) {
        double v_in = k <= 200 ? 1.0 : -1.0, before = out;
        out -= v_in * dt / rc; /* v_out = -(1/RC) * the integral of v_in */
        if (k % 50 == 0) {
            double back = -rc * (out - before) / dt; /* the differentiator: v = -RC dv_in/dt */
            printf("  %.1f ms: in %2.0f V, integrator %7.4f V, differentiator of that %7.4f V\n", k * dt * 1e3, v_in,
                   tidy(out), back);
        }
    }
    return 0;
}
