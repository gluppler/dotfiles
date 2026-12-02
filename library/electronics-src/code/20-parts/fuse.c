/* Choosing a fuse. A fuse carries its rating only in a laboratory at 25 C. Makers advise loading it to about
   75 % of the rating, and less when it is hot; this program takes a typical loss of 0.25 % of the rating per degree
   above 25 C. The rating is the load divided by both factors, rounded up to the next standard value. Switching on
   a capacitive load draws a surge, and a fuse melts on I^2 t, the integral of the current squared: a capacitor C
   charged from V through a resistance R takes V^2 C / (2 R). To survive that surge many thousands of times the
   fuse's melting I^2 t should be about five times larger. A resettable PTC fuse trips when its own heating lifts it
   to its switching temperature, so its hold current falls as the square root of the margin left, 125 C here. */
#include <math.h>
#include <stdio.h>

int main(void)
{
    static const double ratings[] = {0.5, 0.63, 0.8, 1.0, 1.25, 1.6, 2.0, 2.5, 3.15, 4.0, 5.0, 6.3, 8.0, 10.0};
    static const char *names[] = {"USB device", "12 V fan board", "motor driver", "LED strip in a lamp"};
    static const double loads[] = {0.5, 1.2, 3.0, 4.0}, vs[] = {5.0, 12.0, 24.0, 48.0}, rs[] = {0.5, 0.2, 0.1, 0.05};
    static const int ambients[] = {25, 50, 70, 85}, cufs[] = {100, 470, 1000, 2200}, temps[] = {-20, 0, 25, 50, 70, 85};
    double factor, least, pick, c, i2t, hold;
    int i, k;
    printf("  load                  A   ambient C   factor   at least A   fuse A\n");
    for (i = 0; i < 4; i++) {
        factor = 0.75 * (1 - 0.0025 * (ambients[i] - 25));
        least = loads[i] / factor;
        pick = 0.0;
        for (k = 0; k < 14; k++)
            if (pick == 0.0 && ratings[k] >= least)
                pick = ratings[k];
        printf("  %-20s%4.1f%12d%9.3f%13.3f%9.2f\n", names[i], loads[i], ambients[i], factor, least, pick);
    }
    printf("switching on a capacitor\n");
    printf("  capacitor uF    V   R ohm   peak A   tau us   I2t A2s   fuse I2t at least\n");
    for (i = 0; i < 4; i++) {
        c = cufs[i] * 1e-6;
        i2t = vs[i] * vs[i] * c / (2 * rs[i]);
        printf("%14d%5.0f%8.2f%9.0f%9.0f%10.4f%20.4f\n", cufs[i], vs[i], rs[i], vs[i] / rs[i], rs[i] * c * 1e6, i2t,
               5 * i2t);
    }
    printf("a PTC fuse holding 1.10 A at 25 C, switching at 125 C; it trips at about twice its hold current\n");
    printf("  ambient C   hold A   trip A\n");
    for (i = 0; i < 6; i++) {
        hold = 1.10 * sqrt((125 - temps[i]) / 100.0);
        printf("%11d%9.2f%9.2f\n", temps[i], hold, 2 * hold);
    }
    return 0;
}
