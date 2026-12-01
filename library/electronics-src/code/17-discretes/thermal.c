/* Heat in power semiconductors. Heat flows from the junction through the case and a heatsink to the
   air, and each step has a thermal resistance in degrees per watt; in series they add, as resistors do:
   TJ = TA + P (thJC + thCS + thSA). A datasheet's maximum power assumes the case held at 25 C; at a case
   temperature TC the part may dissipate only (TJmax - TC) / thJC. Small packages shed their heat through
   the board's copper and are rated junction to ambient, for a stated area of copper. */
#include <stdio.h>

int main(void)
{
    double vin = 12.0, vout = 5.0, amps = 1.5; /* a linear regulator */
    double ta = 40.0, tj = 110.0;              /* the hottest air, and the junction temperature aimed for */
    double p = (vin - vout) * amps;
    double total = (tj - ta) / p;
    printf("linear regulator, 12 V to 5 V at 1.5 A: %.1f W to get rid of\n", p);
    printf("for the junction to stay at %.0f C in %.0f C air: %.2f C/W in all\n", tj, ta, total);
    double jc = 1.5; /* junction to case, C/W */
    const char *names[] = {"bare tab, thin grease  ", "mica washer and grease ", "insulating silicone pad"};
    const double css[] = {0.2, 0.5, 1.5};
    for (int i = 0; i < 3; i++)
        printf("  %s: heatsink at most %.2f C/W\n", names[i], total - jc - css[i]);
    double tjmax = 175.0;
    jc = 1.0;
    printf("a part rated 150 W with its case at 25 C, junction limit 175 C:\n");
    const double tcs[] = {25.0, 75.0, 100.0, 125.0, 150.0};
    for (int i = 0; i < 5; i++)
        printf("  case at %3.0f C: %5.1f W\n", tcs[i], (tjmax - tcs[i]) / jc);
    double power = 0.8, air = 50.0, limit = 150.0;
    printf("0.8 W in 50 C air, typical junction-to-ambient figures on a small board:\n");
    const char *packs[] = {"SOT-23            ", "SOT-223           ", "DPAK              ", "D2PAK             ",
                           "TO-220 in free air"};
    const double jas[] = {300.0, 70.0, 55.0, 40.0, 62.0};
    for (int i = 0; i < 5; i++) {
        double t = air + power * jas[i];
        printf("  %s %4.0f C/W: junction %4.0f C, %s\n", packs[i], jas[i], t, t <= limit ? "fine" : "too hot");
    }
    return 0;
}
