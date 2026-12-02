/* A Zener diode as a shunt regulator, and a TVS diode as a clamp. The series resistor must pass the
   largest load current plus a little for the Zener at the lowest input: R <= (Vin,min - VZ) / (IL + IZ).
   With no load at the highest input all of it goes through the Zener. Its dynamic resistance rz sets how
   well it regulates. A TVS diode clamps at about VBR + Rd I, where Rd comes from the datasheet's
   breakdown and clamping voltages; a surge from a source resistance Rs drives I = (V - VBR) / (Rs + Rd). */
#include <stdio.h>

static const double E24[] = {1.0, 1.1, 1.2, 1.3, 1.5, 1.6, 1.8, 2.0, 2.2, 2.4, 2.7, 3.0,
                                3.3, 3.6, 3.9, 4.3, 4.7, 5.1, 5.6, 6.2, 6.8, 7.5, 8.2, 9.1};

/* The largest E24 value not above x. */
static double below(double x)
{
    double d = 1.0, best = 0.0;
    while (d * 10 <= x)
        d *= 10;
    for (int i = 0; i < 24; i++)
        if (E24[i] * d <= x)
            best = E24[i] * d;
    return best;
}

int main(void)
{
    double vmin = 9.0, vmax = 15.0, vz = 5.6, iload = 0.020, izmin = 0.005, rz = 10.0;
    double rmax = (vmin - vz) / (iload + izmin);
    double r = below(rmax);
    printf("5.6 V from 9 to 15 V, up to 20 mA: R at most %.1f ohm, use %.0f ohm\n", rmax, r);
    printf("no load at 15 V: Zener %.3f W, resistor %.3f W\n", vz * (vmax - vz) / r, (vmax - vz) * (vmax - vz) / r);
    printf("line regulation, 9 to 15 V with no load: %.0f mV\n", (vmax - vmin) * rz / (r + rz) * 1000);
    printf("load regulation, 0 to 20 mA: %.0f mV\n", iload * rz * r / (r + rz) * 1000);
    double vwm = 28.0, vbr = 31.1, vc = 45.4, ipp = 13.2; /* a 600 W TVS for a 24 V line, rated for 10/1000 us */
    double rd = (vc - vbr) / ipp;
    printf("TVS for a 24 V line: stand-off %.0f V, breakdown %.1f V, %.1f V at %.1f A: Rd %.3f ohm\n", vwm, vbr, vc, ipp, rd);
    const double surges[] = {500.0, 1000.0, 500.0}, rss[] = {42.0, 42.0, 2.0};
    for (int k = 0; k < 3; k++) {
        double i = (surges[k] - vbr) / (rss[k] + rd);
        printf("  %4.0f V through %2.0f ohm: %6.1f A, clamped at %6.1f V, %7.0f W peak\n", surges[k], rss[k], i,
               vbr + rd * i, (vbr + rd * i) * i);
    }
    return 0;
}
