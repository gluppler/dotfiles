/* Inverting, non-inverting, summing and difference amplifiers, with ideal op-amps. */
#include <math.h>
#include <stdio.h>

/* Rounding can leave a remainder such as -2e-15 where the answer is zero; show it as zero. */
static double tidy(double x) { return fabs(x) < 1e-9 ? 0.0 : x; }

static double inverting(double v, double rf, double rin) { return -rf / rin * v; }

static double noninverting(double v, double rf, double rg) { return (1 + rf / rg) * v; }

static double difference(double v1, double v2, double r1, double r2) { return r2 / r1 * (v2 - v1); }

int main(void)
{
    printf("inverting, 100k over 10k: gain %.1f, 0.25 V in gives %.2f V, input impedance 10k\n",
           inverting(1.0, 100e3, 10e3), inverting(0.25, 100e3, 10e3));
    printf("non-inverting, 90k over 10k: gain %.1f; the follower: gain %.1f\n", noninverting(1.0, 90e3, 10e3),
           noninverting(1.0, 0.0, 10e3));
    /* A 4-bit DAC: bit 3 through R, bit 2 through 2R, bit 1 through 4R, bit 0 through 8R, summed into R_f. */
    double r = 10e3, rf = 5e3, high = 3.3;
    const int codes[] = {0, 1, 2, 3, 8, 15};
    for (int k = 0; k < 6; k++) {
        double total = 0.0;
        char bits[5] = {0};
        for (int bit = 0; bit < 4; bit++) {
            if ((codes[k] >> bit) & 1)
                total += high / (r * (1 << (3 - bit)));
            bits[3 - bit] = (codes[k] >> bit) & 1 ? '1' : '0';
        }
        printf("DAC code %2d (%s): %7.4f V\n", codes[k], bits, tidy(-rf * total));
    }
    const double amps[] = {0.5, 1.0, 2.0};
    for (int k = 0; k < 3; k++) {
        double v2 = amps[k] * 0.1; /* across a 0.1 ohm shunt to ground */
        printf("%.1f A through 0.1 ohm, gain 100k / 10k: %.3f V\n", amps[k], difference(0.0, v2, 10e3, 100e3));
    }
    printf("the same shunt on a 12 V rail, inputs 12.000 and 12.100 V: %.3f V\n", difference(12.0, 12.1, 10e3, 100e3));
    return 0;
}
