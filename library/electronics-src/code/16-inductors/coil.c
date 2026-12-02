/* An air-core coil. Wheeler's formula gives the inductance of a single-layer coil of radius r and
   length l, both in centimetres, wound with N turns: L = 0.394 r^2 N^2 / (9 r + 10 l) microhenries,
   good to about 1 % when l > 0.8 r. Inductance grows as N^2. The energy held is L I^2 / 2, and a
   current can change only as fast as V / L allows, so breaking a current makes a voltage L dI/dt. */
#include <stdio.h>

static double wheeler(double r, double length, int turns)
{
    return 0.394 * r * r * turns * turns / (9 * r + 10 * length);
}

int main(void)
{
    printf("single-layer air coils:\n");
    const double rs[] = {0.5, 0.5, 0.5, 1.0, 2.5}, lengths[] = {1.0, 1.0, 2.0, 2.0, 5.0};
    const int turns[] = {10, 20, 20, 20, 40};
    for (int i = 0; i < 5; i++)
        printf("  r %.1f cm, length %.1f cm, %2d turns: %7.3f uH\n", rs[i], lengths[i], turns[i],
               wheeler(rs[i], lengths[i], turns[i]));
    printf("doubling the turns on the same former: x%.2f\n", wheeler(0.5, 1.0, 20) / wheeler(0.5, 1.0, 10));
    const char *names[] = {"relay coil, 0.5 H", "buck inductor, 10 uH", "choke, 10 mH"};
    const double ells[] = {0.5, 10e-6, 10e-3}, currents[] = {0.1, 3.0, 1.0};
    for (int i = 0; i < 3; i++)
        printf("%s at %.1f A holds %8.3f mJ\n", names[i], currents[i], ells[i] * currents[i] * currents[i] / 2 * 1000);
    double ell = 0.5, amps = 0.1, fall = 1e-6;
    printf("breaking 100 mA in a 0.5 H coil within 1 us would need %.0f V; a diode across it lets the current fall "
           "over %.1f ms through 60 ohms of winding\n", ell * amps / fall, ell / 60.0 * 1000);
    double volts = 12.0;
    ell = 10e-6;
    printf("12 V across 10 uH ramps the current at %.1f A/us: 3 A in %.2f us\n", volts / ell / 1e6, 3.0 * ell / volts * 1e6);
    return 0;
}
