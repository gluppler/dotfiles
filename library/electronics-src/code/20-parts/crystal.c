/* A quartz crystal is a mechanical resonator. Electrically it is a series branch, motional inductance Lm,
   capacitance Cm and resistance ESR, beside the holder's capacitance C0. A Pierce oscillator loads it with two
   capacitors in series and the board's stray capacitance, CL = C1 C2 / (C1 + C2) + Cstray, and the crystal runs
   where it resonates with that load, a little above its series resonance: f = fs (1 + Cm / (2 (C0 + CL))). The
   maker calibrates the frequency at one load, and any other load pulls it. The amplifier must overcome the ESR:
   its transconductance must exceed gm_crit = 4 ESR (2 pi f)^2 (C0 + CL)^2, by five times as the usual rule. The
   power lost in the ESR, the drive level, must stay within the crystal's rating; here the crystal sees 1 V peak. */
#include <math.h>
#include <stdio.h>

static const double PI = 3.14159265358979323846;

int main(void)
{
    static const double e12[] = {4.7, 5.6, 6.8, 8.2, 10.0, 12.0, 15.0, 18.0, 22.0, 27.0, 33.0, 39.0, 47.0};
    static const char *names[] = {"32.768 kHz fork", "8 MHz HC-49/S", "16 MHz 3.2x2.5", "25 MHz 2.5x2.0",
                                  "40 MHz 2.0x1.6"};
    static const double fs[] = {32768.0, 8e6, 16e6, 25e6, 40e6}, cls[] = {12.5, 20.0, 18.0, 9.0, 8.0};
    static const double c0s[] = {1.3, 5.0, 3.0, 2.0, 1.5}, cms[] = {0.0025, 0.015, 0.005, 0.004, 0.004};
    static const double esrs[] = {70000.0, 80.0, 40.0, 50.0, 60.0}, loads[] = {10.0, 14.0, 18.0, 22.0, 26.0};
    static const double amps[] = {1.5e-3, 5e-3, 12e-3};
    double stray = 4.5, exact, best, got, error, w, load, gm, irms, ppm, margin;
    int i, k;
    printf("Pierce oscillator, stray %.1f pF: C1 = C2 = 2 (CL - Cstray), then the nearest E12 value\n", stray);
    printf("  crystal            CL pF  C1=C2 pF  E12 pF  CL got  error ppm  gm_crit uA/V  drive uW\n");
    for (i = 0; i < 5; i++) {
        exact = 2 * (cls[i] - stray);
        best = e12[0];
        for (k = 0; k < 13; k++)
            if (fabs(e12[k] - exact) < fabs(best - exact))
                best = e12[k];
        got = best / 2 + stray;
        error = cms[i] / 2 * (1 / (c0s[i] + got) - 1 / (c0s[i] + cls[i])) * 1e6;
        w = 2 * PI * fs[i];
        load = (c0s[i] + cls[i]) * 1e-12;
        gm = 4 * esrs[i] * w * w * load * load * 1e6;
        irms = w * load / sqrt(2);
        printf("  %-17s%6.1f%10.1f%8.1f%8.2f%11.2f%14.2f%10.2f\n", names[i], cls[i], exact, best, got, error, gm,
               irms * irms * esrs[i] * 1e6);
    }
    printf("the 16 MHz crystal, calibrated at 18 pF, under other loads\n");
    printf("  load pF   offset ppm   offset Hz\n");
    for (i = 0; i < 5; i++) {
        ppm = 0.005 / 2 * (1 / (3.0 + loads[i]) - 1 / (3.0 + 18.0)) * 1e6;
        printf("%9.1f%13.2f%12.1f\n", loads[i], ppm, ppm * 16);
    }
    printf("pulling at 18 pF: %.2f ppm per pF\n", 0.005 / (2 * 21.0 * 21.0) * 1e6);
    w = 2 * PI * 16e6;
    gm = 4 * 40.0 * w * w * 21e-12 * 21e-12;
    for (i = 0; i < 3; i++) {
        margin = amps[i] / gm;
        printf("an amplifier of %.1f mA/V gives the 16 MHz crystal a margin of %.2f: %s\n", amps[i] * 1000, margin,
               margin >= 5 ? "enough" : "too little");
    }
    return 0;
}
