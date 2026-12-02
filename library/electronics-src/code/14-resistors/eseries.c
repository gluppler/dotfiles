/* E-series values: n values per decade, each about 10^(1/n) times the last, rounded to two
   significant figures for E3 to E24 and three for E48 to E192. The rule against the old E24 list,
   whether a series with its tolerance covers every value, and the nearest values to some targets. */
#include <math.h>
#include <stdio.h>

static const int E24[24] = {10, 11, 12, 13, 15, 16, 18, 20, 22, 24, 27, 30, 33, 36, 39, 43, 47, 51, 56, 62, 68, 75, 82, 91};

/* The k-th value of series En by the rule: 10..99 for n <= 24, 100..999 above. */
static int rule(int n, int k)
{
    double scale = n <= 24 ? 10 : 100;
    return (int)floor(scale * pow(10, (double)k / n) + 0.5);
}

/* Value k of En as used (E24 from its list); k = n is the first value of the next decade. */
static int mantissa(int n, int k)
{
    if (k == n)
        return n <= 24 ? 100 : 1000;
    return n == 24 ? E24[k] : rule(n, k);
}

/* 10 to the integer power e, as a double, by repeated multiplying. */
static double power(int e)
{
    double p = 1.0;
    for (int i = 0; i < e; i++)
        p = p * 10;
    return p;
}

int main(void)
{
    printf("E96 by the rule, 100 to 976:\n");
    for (int row = 0; row < 8; row++)
        for (int j = 0; j < 12; j++)
            printf("%4d%s", rule(96, 12 * row + j), j == 11 ? "\n" : " ");
    printf("E24: the rule against the list in use:\n");
    for (int k = 0; k < 24; k++)
        if (rule(24, k) != E24[k])
            printf("  step %2d: rule %d, in use %d\n", k, rule(24, k), E24[k]);
    printf("E12 is every second E24 value:");
    for (int k = 0; k < 24; k += 2)
        printf(" %d", E24[k]);
    printf("\nE6 is every fourth:");
    for (int k = 0; k < 24; k += 4)
        printf(" %d", E24[k]);
    printf(" and E3 every eighth:");
    for (int k = 0; k < 24; k += 8)
        printf(" %d", E24[k]);
    printf("\n");
    const int ns[] = {6, 12, 24, 48, 96, 192};
    const double tols[] = {20, 10, 5, 2, 1, 0.5};
    for (int i = 0; i < 6; i++) {
        double step = pow(10, 1.0 / ns[i]);
        double span = (1 + tols[i] / 100) / (1 - tols[i] / 100);
        printf("E%-3d at %4.1f%%: step x%.4f, band spans x%.4f: %s\n", ns[i], tols[i], step, span,
               span >= step ? "the tolerance bands overlap, every value is covered" : "gaps between the bands");
    }
    const double targets[] = {4900.0, 1234.0, 7000.0, 62.0};
    for (int t = 0; t < 4; t++) {
        double target = targets[t];
        int d = (int)floor(log10(target));
        for (int pass = 0; pass < 2; pass++) {
            int n = pass == 0 ? 24 : 96, digits = pass == 0 ? 2 : 3;
            double best = 0.0, err = 1e9;
            for (int k = 0; k <= n; k++) {
                int e = d - (digits - 1);
                double value = e >= 0 ? mantissa(n, k) * power(e) : mantissa(n, k) / power(-e);
                double gap = fabs(log(target / value));
                if (gap < err) {
                    best = value;
                    err = gap;
                }
            }
            if (n == 24)
                printf("wanted %.1f ohm: nearest E24 %.1f (%.2f%%)", target, best, (best - target) / target * 100);
            else
                printf(", nearest E96 %.1f (%.2f%%)\n", best, (best - target) / target * 100);
        }
    }
    return 0;
}
