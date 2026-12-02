/* Characteristic impedance from the shape of the conductors. */
#include <math.h>
#include <stdio.h>

static const double C0 = 299792458.0;     /* speed of light in vacuum, m/s */
static const double ETA0 = 376.730313668; /* impedance of free space, ohm */
static const double PI = 3.14159265358979323846;

/* Effective permittivity and Z0 of a thin microstrip (Hammerstad and Wheeler). */
static double microstrip(double w, double h, double er, double *e_eff)
{
    double u = w / h;
    *e_eff = (er + 1) / 2 + (er - 1) / 2 / sqrt(1 + 12 / u);
    if (u <= 1)
        return 60 / sqrt(*e_eff) * log(8 / u + u / 4);
    return 120 * PI / (sqrt(*e_eff) * (u + 1.393 + 0.667 * log(u + 1.444)));
}

/* Strip width for a wanted Z0: the inverse of the formulas above. */
static double microstrip_width(double z0, double h, double er)
{
    double a = z0 / 60 * sqrt((er + 1) / 2) + (er - 1) / (er + 1) * (0.23 + 0.11 / er);
    double b = 377 * PI / (2 * z0 * sqrt(er));
    double u = 8 * exp(a) / (exp(2 * a) - 2);
    if (u > 2)
        u = 2 / PI * (b - 1 - log(2 * b - 1) + (er - 1) / (2 * er) * (log(b - 1) + 0.39 - 0.61 / er));
    return u * h;
}

/* The IPC-2141 approximation, which includes the copper thickness t. */
static double ipc_microstrip(double w, double h, double t, double er)
{
    return 87 / sqrt(er + 1.41) * log(5.98 * h / (0.8 * w + t));
}

/* Width of a thin strip centred between planes b apart, for a wanted Z0. */
static double stripline_width(double z0, double b, double er)
{
    double x = 30 * PI / (sqrt(er) * z0) - 0.441;
    if (sqrt(er) * z0 < 120)
        return x * b;
    return (0.85 - sqrt(0.6 - x)) * b;
}

static double coax(double d_outer, double d_inner, double er)
{
    return ETA0 / (2 * PI * sqrt(er)) * log(d_outer / d_inner);
}

int main(void)
{
    double er = 4.3, h = 0.2e-3, e_eff;
    double w = microstrip_width(50, h, er);
    double z0 = microstrip(w, h, er, &e_eff);
    double v = C0 / sqrt(e_eff);

    printf("microstrip on FR-4 (er %.1f, h %.2f mm): 50 ohm needs w = %.3f mm\n", er, h * 1e3, w * 1e3);
    printf("  check: er_eff %.3f, Z0 %.1f ohm; IPC-2141 with 35 um copper gives %.1f ohm\n",
           e_eff, z0, ipc_microstrip(w, h, 35e-6, er));
    printf("  per metre: L %.1f nH, C %.1f pF, delay %.2f ns\n", z0 / v * 1e9, 1 / (z0 * v) * 1e12, 1 / v * 1e9);
    printf("stripline (er %.1f, planes 0.50 mm apart): 50 ohm needs w = %.3f mm\n",
           er, stripline_width(50, 0.5e-3, er) * 1e3);
    printf("coax (er 2.25, d 0.90 mm, D 2.95 mm): Z0 %.1f ohm\n", coax(2.95, 0.90, 2.25));
    return 0;
}
