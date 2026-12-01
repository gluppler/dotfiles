/* Resistance against temperature, R(T) = R0 (1 + alpha (T - 25 C)), and what it does to a 1:1
   divider. Separate parts may drift in opposite directions; the parts of a network drift together, so
   only their difference, the tracking, moves the ratio. Then the voltage coefficient, and a
   worst-case budget of tolerance, temperature and life drift for three kinds of part. */
#include <stdio.h>

/* Resistance at t C of a part that is r0 at 25 C, with a tempco in ppm per C. */
static double r_at(double r0, double ppm, double t)
{
    return r0 * (1 + ppm * 1e-6 * (t - 25));
}

int main(void)
{
    const int temps[] = {-40, 25, 85, 125};
    printf("10 kohm at 100 ppm/C:");
    for (int i = 0; i < 4; i++)
        printf(" %d C %.1f ohm%s", temps[i], r_at(10e3, 100, temps[i]), i < 3 ? "," : "\n");
    const char *labels[] = {"separate parts, +100 and -100 ppm/C", "thin-film network, 25 ppm/C tracking to 2",
                            "foil network, 2 ppm/C tracking to 0.4"};
    const double tops[] = {100, 25, 2}, bottoms[] = {-100, 23, 1.6};
    for (int k = 0; k < 3; k++) {
        printf("%s:\n", labels[k]);
        const int ends[] = {-40, 85};
        for (int j = 0; j < 2; j++) {
            double upper = r_at(10e3, tops[k], ends[j]), lower = r_at(10e3, bottoms[k], ends[j]);
            double ratio = lower / (upper + lower);
            printf("  at %3d C the 1:1 divider gives %.6f, %.1f ppm off\n", ends[j], ratio, (ratio - 0.5) / 0.5 * 1e6);
        }
    }
    const int volts[] = {50, 200};
    for (int k = 0; k < 2; k++)
        printf("5 ppm/V with %d V across it: %.3f%% lower\n", volts[k], 5e-6 * volts[k] * 100);
    printf("worst case from -40 to 85 C, the 65 C furthest from 25 C:\n");
    const char *kinds[] = {"thick film", "thin film", "metal foil"};
    const double tols[] = {1.0, 0.1, 0.01}, ppms[] = {100, 25, 2}, lives[] = {1.0, 0.25, 0.02};
    for (int k = 0; k < 3; k++) {
        double swing = ppms[k] * 1e-6 * 65 * 100;
        printf("  %-10s: %.2f%% tolerance + %.4f%% temperature + %.2f%% life = %.4f%%\n", kinds[k], tols[k], swing,
               lives[k], tols[k] + swing + lives[k]);
    }
    return 0;
}
