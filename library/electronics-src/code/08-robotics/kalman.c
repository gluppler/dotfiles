/* A one-variable Kalman filter on noisy readings of a slowly drifting value, as in the
   figure: the estimate, its variance and gain, the gain it settles to, and a larger Q. */
#include <math.h>
#include <stdio.h>

#define READINGS 120
static unsigned long long seed = 5;

static double uniform(void)
{
    seed = (seed * 1103515245ULL + 12345ULL) % 2147483648ULL;
    return seed / 2147483648.0;
}

/* Roughly normal, with a standard deviation of 1: three uniform numbers added. */
static double noise(void)
{
    double total = uniform();
    total += uniform();
    total += uniform();
    return (total - 1.5) * 2;
}

/* The estimate, its variance and the gain after each reading. */
static void kalman(const double *readings, double q, double r, double out[][3])
{
    double x = 0.0, p = 1000.0;
    for (int n = 0; n < READINGS; n++) {
        p += q;                        /* predict: the value may have drifted */
        double k = p / (p + r);        /* gain: how far to trust the new reading */
        x += k * (readings[n] - x);    /* update: move towards it */
        p *= 1 - k;                    /* and become more certain */
        out[n][0] = x;
        out[n][1] = p;
        out[n][2] = k;
    }
}

int main(void)
{
    double truth[READINGS], readings[READINGS], slow[READINGS][3], fast[READINGS][3];
    for (int n = 0; n < READINGS; n++) {
        truth[n] = 20 + 0.02 * n;
        readings[n] = truth[n] + noise();
    }
    kalman(readings, 0.01, 1.0, slow);
    kalman(readings, 0.1, 1.0, fast);
    /* With R = 1, P after each update equals K, so the table shows the spread sqrt(P) instead. */
    printf("                     Q = 0.01                   Q = 0.1\n");
    printf("  n  truth reading   estimate  sqrt P       K   estimate  sqrt P       K\n");
    const int rows[] = {0, 1, 2, 4, 9, 19, 39, 79, 119};
    for (int j = 0; j < 9; j++) {
        int n = rows[j];
        printf("%3d %6.2f %7.2f   %8.3f %7.3f %7.4f   %8.3f %7.3f %7.4f\n", n, truth[n], readings[n], slow[n][0],
               sqrt(slow[n][1]), slow[n][2], fast[n][0], sqrt(fast[n][1]), fast[n][2]);
    }
    double raw = 0.0;
    for (int n = 60; n < READINGS; n++)
        raw += (readings[n] - truth[n]) * (readings[n] - truth[n]);
    printf("readings: %.3f RMS off over the last 60\n", sqrt(raw / 60));
    for (int j = 0; j < 2; j++) {
        double q = j == 0 ? 0.01 : 0.1, (*results)[3] = j == 0 ? slow : fast;
        double pm = (q + sqrt(q * q + 4 * q * 1.0)) / 2; /* P^- once settled, from P^- = P^- R / (P^- + R) + Q */
        double error = 0.0;
        for (int n = 60; n < READINGS; n++)
            error += (results[n][0] - truth[n]) * (results[n][0] - truth[n]);
        printf("Q = %.2f: K settles to %.4f, and (Q + sqrt(Q^2 + 4 Q R)) / 2 = P^- gives %.4f; %.3f RMS off over the "
               "last 60\n",
               q, results[READINGS - 1][2], pm / (pm + 1.0), sqrt(error / 60));
    }
    return 0;
}
