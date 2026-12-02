/* Differential drive: wheel speeds to speed, turn rate and turning radius; then odometry
   from encoder counts against the exact path, and the drift from a track width 2% wrong. */
#include <math.h>
#include <stdio.h>

static const double PI = 3.14159265358979323846;
#define TRACK 0.15 /* m between the wheels */
static double per_count; /* m per encoder count: a 65 mm wheel, 360 counts a turn */

/* Ten counts a period on each wheel for 50 periods, then 8 left and 12 right for 100. */
static void odometry(double track, double *px, double *py, double *ptheta)
{
    const int segments[2][3] = {{10, 10, 50}, {8, 12, 100}};
    double x = 0.0, y = 0.0, theta = 0.0;
    for (int s = 0; s < 2; s++)
        for (int n = 0; n < segments[s][2]; n++) {
            double dl = segments[s][0] * per_count, dr = segments[s][1] * per_count;
            double ds = (dr + dl) / 2, dtheta = (dr - dl) / track;
            x += ds * cos(theta + dtheta / 2); /* along the average heading */
            y += ds * sin(theta + dtheta / 2);
            theta += dtheta;
        }
    *px = x;
    *py = y;
    *ptheta = theta;
}

int main(void)
{
    per_count = PI * 0.065 / 360;
    const double speeds[4][2] = {{0.2, 0.2}, {0.1, 0.2}, {0.15, 0.25}, {-0.1, 0.1}};
    for (int k = 0; k < 4; k++) {
        double vl = speeds[k][0], vr = speeds[k][1], v = (vr + vl) / 2, w = (vr - vl) / TRACK;
        printf("v_l %5.2f, v_r %5.2f m/s: v = %.3f m/s, omega = %.3f rad/s", vl, vr, v, w);
        if (vr == vl)
            printf(", straight on\n");
        else
            printf(", R = %.3f m\n", TRACK / 2 * (vr + vl) / (vr - vl));
    }
    double x, y, theta;
    odometry(TRACK, &x, &y, &theta);
    printf("odometry:  x %.4f m, y %.4f m, heading %.3f degrees\n", x, y, theta * 180 / PI);
    /* The exact path: 500 counts straight, then an arc of radius R through 400 counts' difference. */
    double start = 500 * per_count, radius = TRACK / 2 * (12 + 8) / (12 - 8);
    double turned = 100 * (12 - 8) * per_count / TRACK;
    double ex = start + radius * sin(turned), ey = radius * (1 - cos(turned));
    printf("exact arc: x %.4f m, y %.4f m, heading %.3f degrees\n", ex, ey, turned * 180 / PI);
    printf("odometry is off by %.4f mm\n", 1000 * sqrt((x - ex) * (x - ex) + (y - ey) * (y - ey)));
    double wx, wy, wtheta;
    odometry(TRACK * 1.02, &wx, &wy, &wtheta);
    printf("with the track width taken 2%% too wide: heading %.3f degrees, off by %.1f mm\n", wtheta * 180 / PI,
           1000 * sqrt((wx - ex) * (wx - ex) + (wy - ey) * (wy - ey)));
    return 0;
}
