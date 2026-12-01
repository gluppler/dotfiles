/* Which switch for 400 V? A MOSFET in conduction is a resistance, so its drop grows with current, and a
   high-voltage silicon MOSFET's resistance is large and doubles or more when hot. An IGBT behaves like a
   fixed drop and a small resistance, V0 + r I, as a diode does. Below the current I = V0 / (R - r) the
   MOSFET loses less; above it, the IGBT. A silicon carbide MOSFET moves that crossing far up. */
#include <stdio.h>

int main(void)
{
    double v0 = 0.8, r = 0.032;                    /* 650 V IGBT, hot */
    double si = 0.099 * 2.2, sic = 0.045 * 1.4;    /* 650 V MOSFETs, 25 C resistance times their rise at 125 C */
    printf("hot resistances: silicon superjunction %.0f mOhm, silicon carbide %.0f mOhm; IGBT %.1f V + %.0f mOhm\n",
           si * 1000, sic * 1000, v0, r * 1000);
    printf("the IGBT drops less above %.1f A against silicon, %.1f A against SiC\n", v0 / (si - r), v0 / (sic - r));
    printf("    A    drop: Si     SiC   IGBT     loss: Si     SiC    IGBT   least\n");
    const double currents[] = {3.0, 6.0, 12.0, 24.0, 50.0};
    for (int i = 0; i < 5; i++) {
        double amps = currents[i];
        double ds = amps * si, dc = amps * sic, di = v0 + r * amps;
        const char *least = ds <= dc && ds <= di ? "Si" : dc <= di ? "SiC" : "IGBT";
        printf("%5.0f %12.2f %7.2f %6.2f %13.1f %7.1f %7.1f   %s\n", amps, ds, dc, di, amps * ds, amps * dc, amps * di,
               least);
    }
    return 0;
}
