/* A real inductor: its inductance, the resistance of its wire in series, and the capacitance between
   its turns across both, Z = (R + j w L) / (1 - w^2 L C + j w R C). Below its self-resonant frequency
   f0 = 1 / (2 pi sqrt(L C)) it acts as an inductor; above, as a capacitor. Q = w L / R says how little
   it loses, with R the resistance at the working frequency, which skin effect and core loss make far
   larger than the DC resistance. Current crowds to the surface of a wire within a skin depth
   d = sqrt(rho / (pi f mu)), so only an outer ring of a thick wire carries it, and its resistance rises. */
#include <math.h>
#include <stdio.h>

int main(void)
{
    const double PI = 3.14159265358979323846;
    /* name, L, DC resistance, resistance where it is used, that frequency, capacitance across it */
    const char *names[] = {"100 nH wirewound chip", "10 uH shielded power", "1 mH drum"};
    const double ells[] = {100e-9, 10e-6, 1e-3}, rs[] = {0.08, 0.025, 2.5}, racs[] = {0.6, 1.8, 2.5};
    const double fuses[] = {1e8, 1e6, 1e4}, cs[] = {0.05e-12, 4e-12, 8e-12};
    printf("part                    f0 MHz   Q where used      |Z| at 100 kHz   1 MHz      10 MHz    100 MHz\n");
    for (int i = 0; i < 3; i++) {
        double f0 = 1 / (2 * PI * sqrt(ells[i] * cs[i]));
        printf("%-22s %8.2f %6.1f at %5.2f MHz", names[i], f0 / 1e6, 2 * PI * fuses[i] * ells[i] / racs[i], fuses[i] / 1e6);
        double fq = 1e5;
        for (int k = 0; k < 4; k++, fq *= 10) {
            double w = 2 * PI * fq;
            double nr = rs[i], ni = w * ells[i], dr = 1 - w * w * ells[i] * cs[i], di = w * rs[i] * cs[i];
            printf(" %10.2f%c", hypot(nr, ni) / hypot(dr, di), ni * dr - nr * di > 0 ? 'L' : 'C');
        }
        printf("\n");
    }
    double rho = 1.72e-8, mu0 = 4e-7 * PI; /* copper, ohm m; H/m */
    double radius = 0.5e-3;                /* a 1 mm wire */
    printf("copper skin depth, and the resistance of 1 mm wire against its DC value:\n");
    const double fqs[] = {50.0, 1e4, 1e5, 1e6, 1e7, 1e8};
    for (int i = 0; i < 6; i++) {
        double depth = sqrt(rho / (PI * fqs[i] * mu0));
        double inner = fmax(radius - depth, 0.0);
        double ratio = radius * radius / (radius * radius - inner * inner);
        printf("  %11.0f Hz: %8.2f um, x%6.2f\n", fqs[i], depth * 1e6, ratio);
    }
    return 0;
}
