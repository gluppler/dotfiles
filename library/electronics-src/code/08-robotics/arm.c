/* A two-link arm: forward kinematics, inverse kinematics with both elbow solutions,
   and each solution run forwards again to check it reaches the target. */
#include <math.h>
#include <stdio.h>

static const double PI = 3.14159265358979323846, L1 = 1.0, L2 = 0.8; /* link lengths, m */

static void forward(double t1, double t2, double *x, double *y)
{
    *x = L1 * cos(t1) + L2 * cos(t1 + t2);
    *y = L1 * sin(t1) + L2 * sin(t1 + t2);
}

/* Joint angles in radians that put the tip at (x, y); 0 if out of reach.
   elbow +1 bends the elbow below the line from base to tip, -1 above it. */
static int solve(double x, double y, int elbow, double *t1, double *t2)
{
    double c = (x * x + y * y - L1 * L1 - L2 * L2) / (2 * L1 * L2);
    if (fabs(c) > 1)
        return 0;
    *t2 = atan2(elbow * sqrt(1 - c * c), c);
    *t1 = atan2(y, x) - atan2(L2 * sin(*t2), L1 + L2 * cos(*t2));
    return 1;
}

int main(void)
{
    double targets[4][2] = {{0, 0}, {1.2, 0.6}, {0.3, -0.4}, {2.0, 0.5}};
    forward(35 * PI / 180, 70 * PI / 180, &targets[0][0], &targets[0][1]);
    printf("forward: theta1 35, theta2 70 degrees put the tip at (%.4f, %.4f)\n", targets[0][0], targets[0][1]);
    for (int k = 0; k < 4; k++) {
        double x = targets[k][0], y = targets[k][1];
        for (int elbow = 1; elbow >= -1; elbow -= 2) {
            double t1, t2, fx, fy;
            if (!solve(x, y, elbow, &t1, &t2)) {
                printf("(%.4f, %.4f): out of reach, %.4f m away against l1 + l2 = %.1f m\n", x, y, sqrt(x * x + y * y),
                       L1 + L2);
                break;
            }
            forward(t1, t2, &fx, &fy);
            printf("(%.4f, %.4f) elbow %s: theta1 %9.4f, theta2 %9.4f degrees; forwards again: (%.4f, %.4f)\n", x, y,
                   elbow > 0 ? "down" : "up  ", t1 * 180 / PI, t2 * 180 / PI, fx, fy);
        }
    }
    return 0;
}
