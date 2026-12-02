/* Skin depth and the two losses of a 50 ohm microstrip on FR-4. */
#include <math.h>
#include <stdio.h>

static const double PI = 3.14159265358979323846;
static const double C0 = 299792458.0;
static const double MU0 = 4e-7 * 3.14159265358979323846; /* permeability of free space, H/m */
static const double SIGMA = 5.8e7;                        /* conductivity of copper, S/m */

static double skin_depth(double f)
{
    return 1 / sqrt(PI * f * MU0 * SIGMA);
}

/* Conductor and dielectric attenuation in dB per metre. */
static void microstrip_loss(double f, double w, double z0, double er, double e_eff, double tan_d,
                            double *ac, double *ad)
{
    double db = 20 / log(10);                      /* decibels per neper */
    double rs = sqrt(PI * f * MU0 / SIGMA);        /* surface resistance, ohm per square */
    double k0 = 2 * PI * f / C0;
    *ac = db * rs / (z0 * w);
    *ad = db * (k0 * er * (e_eff - 1) * tan_d / (2 * sqrt(e_eff) * (er - 1)));
}

int main(void)
{
    double w = 0.389e-3, z0 = 50.2, er = 4.3, e_eff = 3.266, tan_d = 0.02;
    const double freqs[] = {0.1e9, 1e9, 5e9, 10e9};

    printf("50 ohm microstrip, w 0.389 mm on FR-4 (er 4.3, tan d 0.02):\n");
    for (int i = 0; i < 4; i++) {
        double f = freqs[i], ac, ad;
        microstrip_loss(f, w, z0, er, e_eff, tan_d, &ac, &ad);
        printf("  %.1f GHz: skin depth %.2f um, conductor %.2f dB/m, dielectric %.2f dB/m, "
               "250 mm loses %.2f dB\n", f / 1e9, skin_depth(f) * 1e6, ac, ad, (ac + ad) * 0.25);
    }
    return 0;
}
