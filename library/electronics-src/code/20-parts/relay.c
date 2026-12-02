/* A relay coil is an inductance L in series with a resistance R. At its rated voltage it draws V / R; once the
   armature has pulled in it holds at well under that, and since a coil's power goes as the square of its voltage,
   driving it with PWM after pull-in saves most of the power. When the driver turns off, the coil's current must
   keep flowing somewhere. Through a plain diode it decays slowly, with time constant L / R, so the contacts open
   late and slowly; a Zener in series with the diode lets the switch's voltage rise to V + Vz + Vd and stops the
   current in t = (L / R) ln(1 + I R / (Vz + Vd)). The Verilog module is the driver: full on for the pull-in time,
   then PWM; its testbench counts in clocks rather than milliseconds. */
#include <math.h>
#include <stdio.h>

int main(void)
{
    static const double vs[] = {5.0, 12.0, 24.0}, rs[] = {70.0, 400.0, 1600.0};
    static const char *names[] = {"diode                 ", "diode and 12 V Zener  ", "diode and 24 V Zener  ",
                                  "diode and 33 V Zener  "};
    static const double clamps[] = {0.7, 12.7, 24.7, 33.7};
    double inductance = 0.5, r = 400.0, v = 12.0, i, tau;
    int k, cycle, on, pull = 6, period = 5, high = 2, t = 0, phase = 0, drive = 0;
    char ons[27], drives[27];
    printf("  coil      ohm     mA    mW   held by PWM at 40 %%, mW\n");
    for (k = 0; k < 3; k++)
        printf("  %4.0f V%8.0f%7.1f%6.0f%12.1f\n", vs[k], rs[k], vs[k] / rs[k] * 1000, vs[k] * vs[k] / rs[k] * 1000,
               0.16 * vs[k] * vs[k] / rs[k] * 1000);
    i = v / r;
    tau = inductance / r;
    printf("the 12 V coil, %.1f H: %.0f mA, L / R = %.3f ms\n", inductance, i * 1000, tau * 1000);
    printf("  clamp                 switch sees V   current gone after ms\n");
    for (k = 0; k < 4; k++)
        printf("  %s%13.1f%24.3f\n", names[k], v + clamps[k], tau * log(1 + i * r / clamps[k]) * 1000);
    printf("with no clamp, stopping %.0f mA in 100 ns would take L dI/dt = %.0f V; something breaks down first\n",
           i * 1000, inductance * i / 100e-9);
    for (cycle = 0; cycle < 26; cycle++) {
        on = cycle >= 2 && cycle < 22;
        if (!on) {
            t = 0;
            phase = 0;
            drive = 0;
        } else if (t < pull) {
            t++;
            drive = 1;
        } else {
            drive = phase < high;
            phase = phase == period - 1 ? 0 : phase + 1;
        }
        ons[cycle] = on ? '1' : '0';
        drives[cycle] = (char)('0' + drive);
    }
    ons[26] = drives[26] = '\0';
    printf("driver: pull-in for %d clocks, then %d of every %d\n", pull, high, period);
    printf("  on     %s\n  drive  %s\n", ons, drives);
    return 0;
}
