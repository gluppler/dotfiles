/* The Jacobian of a two-link arm: tip velocity from joint speeds, checked by moving the
   joints a little; joint torques from a force at the tip; the determinant near a singularity;
   and the same arm built from Denavit-Hartenberg transforms. */
#include <math.h>
#include <stdio.h>

static const double PI = 3.14159265358979323846, L1 = 1.0, L2 = 0.8; /* link lengths, m */

typedef struct { double m[4][4]; } mat4;

/* Rounding can leave a remainder such as -1e-16 where the answer is zero; show it as zero. */
static double tidy(double x) { return fabs(x) < 1e-9 ? 0.0 : x; }

static void forward(double t1, double t2, double *x, double *y)
{
    *x = L1 * cos(t1) + L2 * cos(t1 + t2);
    *y = L1 * sin(t1) + L2 * sin(t1 + t2);
}

static void jacobian(double t1, double t2, double j[2][2])
{
    double s1 = sin(t1), c1 = cos(t1), s12 = sin(t1 + t2), c12 = cos(t1 + t2);
    j[0][0] = -L1 * s1 - L2 * s12;
    j[0][1] = -L2 * s12;
    j[1][0] = L1 * c1 + L2 * c12;
    j[1][1] = L2 * c12;
}

/* One link's Denavit-Hartenberg transform. */
static mat4 dh(double theta, double d, double a, double alpha)
{
    double ct = cos(theta), st = sin(theta), ca = cos(alpha), sa = sin(alpha);
    mat4 t = {{{ct, -st * ca, st * sa, a * ct}, {st, ct * ca, -ct * sa, a * st}, {0.0, sa, ca, d}, {0.0, 0.0, 0.0, 1.0}}};
    return t;
}

static mat4 multiply(mat4 a, mat4 b)
{
    mat4 out;
    for (int i = 0; i < 4; i++)
        for (int j = 0; j < 4; j++) {
            double total = 0.0;
            for (int k = 0; k < 4; k++)
                total += a.m[i][k] * b.m[k][j];
            out.m[i][j] = total;
        }
    return out;
}

int main(void)
{
    double t1 = 30 * PI / 180, t2 = 60 * PI / 180, j[2][2];
    jacobian(t1, t2, j);
    printf("theta1 30, theta2 60 degrees: J = [[%.4f, %.4f], [%.4f, %.4f]]\n", tidy(j[0][0]), tidy(j[0][1]),
           tidy(j[1][0]), tidy(j[1][1]));
    double w1 = 0.5, w2 = -0.2; /* joint speeds, rad/s */
    double vx = j[0][0] * w1 + j[0][1] * w2, vy = j[1][0] * w1 + j[1][1] * w2;
    double h = 0.0001; /* seconds: move the joints this long either way and see where the tip goes */
    double ax, ay, bx, by;
    forward(t1 - w1 * h, t2 - w2 * h, &ax, &ay);
    forward(t1 + w1 * h, t2 + w2 * h, &bx, &by);
    printf("joints at 0.5 and -0.2 rad/s: J w = (%.4f, %.4f) m/s; moving the joints: (%.4f, %.4f) m/s\n", vx, vy,
           (bx - ax) / (2 * h), (by - ay) / (2 * h));
    double fx = 0.0, fy = -10.0; /* a load pulling the tip down */
    printf("10 N pulling the tip down: J^T F = (%.4f, %.4f) N m at the joints\n", tidy(j[0][0] * fx + j[1][0] * fy),
           tidy(j[0][1] * fx + j[1][1] * fy));
    const int angles[] = {60, 10, 1, 0};
    for (int k = 0; k < 4; k++) {
        int degrees = angles[k];
        jacobian(t1, degrees * PI / 180, j);
        double det = j[0][0] * j[1][1] - j[0][1] * j[1][0];
        double formula = L1 * L2 * sin(degrees * PI / 180);
        if (fabs(det) < 1e-9) {
            printf("theta2 %2d: det J = %.6f, l1 l2 sin(theta2) = %.6f: a singularity, the arm straight out\n", degrees,
                   tidy(det), tidy(formula));
            continue;
        }
        /* Joint speeds for the tip to move at 0.1 m/s along x: w = J^-1 v. */
        w1 = j[1][1] * 0.1 / det;
        w2 = -j[1][0] * 0.1 / det;
        printf("theta2 %2d: det J = %.6f, l1 l2 sin(theta2) = %.6f; 0.1 m/s along x takes %8.4f and %8.4f rad/s\n",
               degrees, det, formula, tidy(w1), tidy(w2));
    }
    mat4 tip = multiply(dh(t1, 0.0, L1, 0.0), dh(t2, 0.0, L2, 0.0));
    double x, y;
    forward(t1, t2, &x, &y);
    printf("A1 A2 times the origin: (%.4f, %.4f, %.4f); forward kinematics: (%.4f, %.4f)\n", tip.m[0][3], tip.m[1][3],
           tidy(tip.m[2][3]), x, y);
    return 0;
}
