/* Losses in diodes. Conducting, a diode behaves like a fixed drop V0 plus a small resistance r, so it
   loses V0 Iavg + r Irms^2. A PN diode switched off while carrying current first conducts backwards
   until its stored charge Qrr is swept out, roughly trr Irrm / 2, and in a converter that costs about
   Qrr V f. A Schottky diode stores no charge but leaks far more, and its leakage roughly doubles for
   every 10 C, which can run away when the diode is hot and the reverse voltage high. */
#include <math.h>
#include <stdio.h>

int main(void)
{
    double iavg = 2.0, duty = 0.5;
    double irms = iavg / sqrt(duty); /* 4 A pulses for half of each cycle */
    printf("2 A average as 4 A pulses at half duty: rms %.3f A\n", irms);
    const char *names[] = {"silicon rectifier  ", "ultrafast silicon  ", "Schottky, 45 V     ", "SiC Schottky, 650 V"};
    const double v0s[] = {0.75, 0.85, 0.35, 0.90}, rs[] = {0.050, 0.060, 0.040, 0.150};
    for (int i = 0; i < 4; i++)
        printf("  %s V0 %.2f V, r %3.0f mOhm: %.2f W\n", names[i], v0s[i], rs[i] * 1000,
               v0s[i] * iavg + rs[i] * irms * irms);
    double v = 48.0, f = 100e3;
    printf("recovery in a 48 V, 100 kHz converter:\n");
    const char *kinds[] = {"ultrafast, 35 ns", "fast, 200 ns    ", "standard, 2 us  "};
    const double trrs[] = {35e-9, 200e-9, 2e-6}, irrms[] = {1.6, 3.0, 4.0};
    for (int i = 0; i < 3; i++) {
        double qrr = trrs[i] * irrms[i] / 2;
        printf("  %s Qrr %6.1f nC: %6.3f W\n", kinds[i], qrr * 1e9, qrr * v * f);
    }
    double ir25 = 50e-6, vr = 40.0;
    printf("a 45 V Schottky at 40 V reverse, leaking 50 uA at 25 C:\n");
    for (int t = 25; t <= 125; t += 25) {
        double ir = ir25 * pow(2, (t - 25) / 10.0);
        printf("  %3d C: %7.3f mA, %6.3f W\n", t, ir * 1e3, ir * vr);
    }
    return 0;
}
