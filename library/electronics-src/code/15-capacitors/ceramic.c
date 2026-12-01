/* Class 2 ceramic capacitors. The EIA code gives the temperature range and how far the value may
   move across it: X7R is -55 to 125 C within 15 %. They also age, losing a fixed share per decade of
   hours since they were last heated past their Curie point, C(t) = C(1 h) (1 - k log10 t); and they
   lose value under DC bias, read here from a curve like the ones datasheets print. */
#include <math.h>
#include <stdio.h>

static const double CURVE[7][2] = {{0.0, 100.0}, {1.0, 92.0}, {2.0, 78.0}, {3.0, 62.0},
                                   {4.0, 49.0},  {5.0, 39.0}, {6.3, 30.0}};

/* Percent of the 0 V value left at v volts, between the points of the curve. */
static double bias(double v)
{
    for (int i = 0; i < 6; i++)
        if (v <= CURVE[i + 1][0])
            return CURVE[i][1] + (CURVE[i + 1][1] - CURVE[i][1]) * (v - CURVE[i][0]) / (CURVE[i + 1][0] - CURVE[i][0]);
    return CURVE[6][1];
}

static int low(char c)
{
    return c == 'X' ? -55 : c == 'Y' ? -30 : 10;
}

static int high(char c)
{
    const int temps[] = {65, 85, 105, 125, 150, 200};
    return temps[c - '4'];
}

static const char *change(char c)
{
    switch (c) {
    case 'P': return "+/-10%";
    case 'R': return "+/-15%";
    case 'S': return "+/-22%";
    case 'T': return "+22/-33%";
    case 'U': return "+22/-56%";
    default: return "+22/-82%";
    }
}

int main(void)
{
    const char *codes[] = {"X7R", "X5R", "X6S", "X8R", "Y5V", "Z5U"};
    for (int i = 0; i < 6; i++)
        printf("%s: %d C to %d C, the value within %s of its 25 C value\n", codes[i], low(codes[i][0]),
               high(codes[i][1]), change(codes[i][2]));
    const char *aged[] = {"X7R", "X5R", "Y5V"};
    const double ks[] = {1.5, 2.5, 6.0};
    for (int i = 0; i < 3; i++)
        printf("%s ageing %.1f%% a decade: 1000 h %.1f%%, 10 years %.1f%%\n", aged[i], ks[i], -ks[i] * log10(1000.0),
               -ks[i] * log10(87660.0));
    printf("a 10 uF 6.3 V X5R 0603 under DC bias:\n");
    const double volts[] = {1.8, 3.3, 5.0};
    for (int i = 0; i < 3; i++)
        printf("  at %.1f V: %.1f%% left, %.2f uF\n", volts[i], bias(volts[i]), 10 * bias(volts[i]) / 100);
    double worst = 10 * 0.9 * bias(3.3) / 100 * (1 - 2.5 * 3 / 100) * 0.85;
    printf("at 3.3 V after 1000 h, at 85 C, and 10%% low from the factory: %.2f uF of the 10 marked\n", worst);
    return 0;
}
