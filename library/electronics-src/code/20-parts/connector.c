/* Current through cables and connectors. Copper's resistance is rho L / A, with rho = 1.72e-8 ohm m at 20 C,
   and a wire of gauge n AWG has diameter 0.127 mm x 92^((36 - n) / 39). Each contact adds tens of milliohms. A
   supply loses voltage on the way out and back, so a USB cable at 3 A drops a large part of 5 V; USB Power
   Delivery raises the voltage, not the current, for more power, and the same loss becomes a small fraction.
   Contacts in parallel share a current, but neighbours warm each other, so a connector's rating per contact
   falls when many of them carry current. */
#include <math.h>
#include <stdio.h>

static const double PI = 3.14159265358979323846;

int main(void)
{
    static const int gauges[] = {20, 24, 28, 32};
    static const double pv[] = {5.0, 9.0, 15.0, 20.0, 20.0, 48.0}, pi[] = {3.0, 3.0, 3.0, 3.0, 5.0, 5.0};
    double rho = 1.72e-8, d, a, loops[4], loop, lost;
    int k;
    printf("  AWG   diameter mm   area mm2   mohm per m\n");
    for (k = 0; k < 4; k++) {
        d = 0.127 * pow(92, (36 - gauges[k]) / 39.0);
        a = PI * d * d / 4;
        printf("%5d%14.3f%11.4f%13.1f\n", gauges[k], d, a, rho / (a * 1e-6) * 1000);
        loops[k] = 2 * rho / (a * 1e-6) + 4 * 0.030;
    }
    printf("a 1 m USB cable: power and ground wires, and four contacts of 30 mohm\n");
    printf("  AWG   loop ohm   drop in V at 0.5 A   1.5 A     3 A     5 A\n");
    for (k = 0; k < 3; k++)
        printf("%5d%11.3f%21.2f%8.2f%8.2f%8.2f\n", gauges[k], loops[k], loops[k] * 0.5, loops[k] * 1.5,
               loops[k] * 3.0, loops[k] * 5.0);
    loop = loops[1];
    printf("USB Power Delivery through the AWG 24 cable\n");
    printf("  contract      W   lost W   lost %%\n");
    for (k = 0; k < 6; k++) {
        lost = pi[k] * pi[k] * loop;
        printf("  %3.0f V %.0f A%6.0f%9.2f%9.1f\n", pv[k], pi[k], pv[k] * pi[k], lost, lost / (pv[k] * pi[k]) * 100);
    }
    printf("10 A on a 2.54 mm header rated 3 A a pin, 70 %% when every pin carries current: %.0f pins each way\n",
           ceil(10 / (3 * 0.7)));
    return 0;
}
