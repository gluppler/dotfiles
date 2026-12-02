/* Antennas and range. A wave's length is c / f. A quarter-wave monopole over a ground plane is about lambda / 4,
   and a printed one on FR-4 is shorter, because part of its field is in the board: here by the square root of
   (1 + 4.4) / 2. Between two antennas in free space the received power follows the Friis formula, in decibels
   Pr = Pt + Gt + Gr - 20 log10(4 pi d / lambda), and the range is where that falls to the receiver's sensitivity
   less a fade margin. Obstacles near the straight line between them matter as well: the first Fresnel zone, of
   radius sqrt(lambda d1 d2 / d), should be mostly clear, which is why long links need tall masts. */
#include <math.h>
#include <stdio.h>

static const double PI = 3.14159265358979323846;

int main(void)
{
    static const char *bands[] = {"433 MHz", "868 MHz", "915 MHz", "2.4 GHz", "5.8 GHz"};
    static const double fs[] = {433.92e6, 868e6, 915e6, 2.44e9, 5.8e9};
    static const int ds[] = {1, 10, 100, 1000};
    static const char *radios[] = {"BLE 1 Mb/s", "Wi-Fi 54 Mb/s", "LoRa SF7 868 MHz", "LoRa SF12 868 MHz"};
    static const double rf[] = {2.44e9, 2.44e9, 868e6, 868e6}, pts[] = {0.0, 17.0, 14.0, 14.0};
    static const double sens[] = {-95.0, -74.0, -123.0, -137.0}, lf[] = {2.44e9, 2.44e9, 868e6, 868e6};
    static const double ld[] = {100.0, 1000.0, 1000.0, 10000.0};
    static const char *links[] = {"2.44 GHz", "2.44 GHz", "868 MHz", "868 MHz"};
    double c = 299792458.0, lam, low, high, allowed, d;
    int k;
    printf("  band        lambda mm   quarter wave mm   printed on FR-4 mm\n");
    for (k = 0; k < 5; k++) {
        lam = c / fs[k] * 1000;
        printf("  %-10s%11.1f%18.1f%21.1f\n", bands[k], lam, lam / 4, lam / 4 / sqrt(2.7));
    }
    printf("  distance m   free-space loss dB at 433.92 MHz   at 2.44 GHz\n");
    for (k = 0; k < 4; k++) {
        low = 20 * log10(4 * PI * ds[k] / (c / 433.92e6));
        high = 20 * log10(4 * PI * ds[k] / (c / 2.44e9));
        printf("%12d%35.2f%14.2f\n", ds[k], low, high);
    }
    printf("range in free space, 2 dBi antennas at both ends, 10 dB fade margin\n");
    printf("  radio               Pt dBm   sensitivity dBm   allowed dB   range m\n");
    for (k = 0; k < 4; k++) {
        allowed = pts[k] + 2.0 + 2.0 - (sens[k] + 10.0);
        d = c / rf[k] / (4 * PI) * pow(10, allowed / 20);
        printf("  %-20s%6.0f%18.0f%13.0f%10.0f\n", radios[k], pts[k], sens[k], allowed, d);
    }
    printf("  link                 distance m   Fresnel radius at midpoint m\n");
    for (k = 0; k < 4; k++)
        printf("  %-20s%11.0f%30.2f\n", links[k], ld[k], sqrt(c / lf[k] * (ld[k] / 2) * (ld[k] / 2) / ld[k]));
    return 0;
}
