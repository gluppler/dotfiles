/* A coil on a magnetic core. The core is a magnetic circuit: a winding of N turns drives a flux
   through the core's reluctance R = l / (mu0 mu_r A), and L = N^2 / R, or L = A_L N^2 with A_L the
   inductance per turn squared. A small air gap adds a large reluctance, so the effective
   permeability falls to mu_r / (1 + mu_r l_g / l_e), and the core takes far more current before the
   flux density B = L I / (N A) reaches saturation. Core loss per volume follows Steinmetz,
   P = k f^alpha B^beta. */
#include <math.h>
#include <stdio.h>

int main(void)
{
    const double PI = 3.14159265358979323846;
    double mu0 = 4e-7 * PI;
    double ae = 40e-6, le = 60e-3, mur = 2400.0, bsat = 0.35; /* m^2, m, relative permeability, T */
    double target = 100e-6;                                   /* H */
    printf("a ferrite core, 40 mm2 across, 60 mm round, mu_r 2400, saturating at 0.35 T:\n");
    const double gaps[] = {0.0, 0.2e-3, 0.5e-3, 1.0e-3};
    for (int i = 0; i < 4; i++) {
        double mue = mur / (1 + mur * gaps[i] / le);
        double al = mu0 * mue * ae / le;
        int turns = (int)ceil(sqrt(target / al));
        double ell = al * turns * turns;
        double isat = bsat * turns * ae / ell;
        printf("  gap %.1f mm: mu_e %7.1f, A_L %7.1f nH, %3d turns for %6.1f uH, saturates at %6.3f A, stores %7.1f uJ\n",
               gaps[i] * 1000, mue, al * 1e9, turns, ell * 1e6, isat, ell * isat * isat / 2 * 1e6);
    }
    double k = 1.27e-6, alpha = 1.3, beta = 2.6; /* illustrative constants: mW/cm3 with f in kHz and B in mT */
    printf("core loss, P = k f^alpha B^beta:\n");
    const int fs[] = {100, 200, 100, 400}, bs[] = {100, 100, 200, 50};
    for (int i = 0; i < 4; i++) {
        double loss = k * pow(fs[i], alpha) * pow(bs[i], beta);
        printf("  %3d kHz, %3d mT peak: %7.1f mW/cm3, %.3f W in 2.4 cm3\n", fs[i], bs[i], loss, loss * 2.4 / 1000);
    }
    return 0;
}
