/* A step launched into a line, bouncing between source and load: the lattice diagram as a loop. */
#include <stdio.h>

static double gamma_of(double r, double z0)
{
    return (r - z0) / (r + z0);
}

/* Far-end voltage after each arrival at the load: at 1, 3, 5, ... times the line delay. */
static void bounce(double vs, double rs, double z0, double rl, int arrivals, double *out)
{
    double gs = gamma_of(rs, z0), gl = gamma_of(rl, z0);
    double wave = vs * z0 / (rs + z0); /* the source sees Z0 until the first reflection returns */
    double v_load = 0.0;
    for (int k = 0; k < arrivals; k++) {
        v_load += wave * (1 + gl);     /* incident plus reflected, at the load */
        wave *= gl * gs;               /* back to the source and reflected again */
        out[k] = v_load;
    }
}

int main(void)
{
    const char *names[] = {"unterminated (10 ohm driver, open end)",
                           "series-terminated (10 ohm driver + 40 ohm)",
                           "end-terminated (10 ohm driver, 50 ohm at the end)"};
    const double rs[] = {10.0, 50.0, 10.0}, rl[] = {1e9, 1e9, 50.0};

    printf("3.3 V step into a 50 ohm line, 1 ns long; far-end voltage at 1, 3, 5, 7 and 9 ns:\n");
    for (int i = 0; i < 3; i++) {
        double v[5];
        bounce(3.3, rs[i], 50.0, rl[i], 5, v);
        printf("  %s:", names[i]);
        for (int k = 0; k < 5; k++)
            printf(" %.3f", v[k]);
        printf(" V\n");
    }
    return 0;
}
