/* Rotations in three dimensions: roll, pitch and yaw as matrices, the angles read back,
   gimbal lock, and quaternions: rotating a vector, chaining rotations, and slerp. */
#include <math.h>
#include <stdio.h>

static const double PI = 3.14159265358979323846;

typedef struct { double m[3][3]; } mat3;
typedef struct { double w, x, y, z; } quat;

/* Rounding can leave a remainder such as -1e-16 where the answer is zero; show it as zero. */
static double tidy(double x) { return fabs(x) < 1e-9 ? 0.0 : x; }

/* The basic rotation about axis 0 (x), 1 (y) or 2 (z). */
static mat3 axis_matrix(int axis, double degrees)
{
    double a = degrees * PI / 180, c = cos(a), s = sin(a);
    mat3 x = {{{1.0, 0.0, 0.0}, {0.0, c, -s}, {0.0, s, c}}};
    mat3 y = {{{c, 0.0, s}, {0.0, 1.0, 0.0}, {-s, 0.0, c}}};
    mat3 z = {{{c, -s, 0.0}, {s, c, 0.0}, {0.0, 0.0, 1.0}}};
    return axis == 0 ? x : axis == 1 ? y : z;
}

static mat3 multiply(mat3 a, mat3 b)
{
    mat3 out;
    for (int i = 0; i < 3; i++)
        for (int j = 0; j < 3; j++) {
            double total = 0.0;
            for (int k = 0; k < 3; k++)
                total += a.m[i][k] * b.m[k][j];
            out.m[i][j] = total;
        }
    return out;
}

/* R = Rz(yaw) Ry(pitch) Rx(roll), in degrees. */
static mat3 attitude(double roll, double pitch, double yaw)
{
    return multiply(axis_matrix(2, yaw), multiply(axis_matrix(1, pitch), axis_matrix(0, roll)));
}

/* The largest difference between two matrices' entries. */
static double difference(mat3 a, mat3 b)
{
    double most = 0.0;
    for (int i = 0; i < 3; i++)
        for (int j = 0; j < 3; j++)
            most = fmax(most, fabs(a.m[i][j] - b.m[i][j]));
    return most;
}

/* q = (cos(theta/2), u sin(theta/2)) for a unit axis u. */
static quat quaternion(double ux, double uy, double uz, double degrees)
{
    double half = degrees * PI / 180 / 2, s = sin(half);
    quat q = {cos(half), ux * s, uy * s, uz * s};
    return q;
}

/* (w1 w2 - v1 . v2, w1 v2 + w2 v1 + v1 x v2) */
static quat qmul(quat a, quat b)
{
    quat q = {a.w * b.w - a.x * b.x - a.y * b.y - a.z * b.z, a.w * b.x + a.x * b.w + a.y * b.z - a.z * b.y,
              a.w * b.y - a.x * b.z + a.y * b.w + a.z * b.x, a.w * b.z + a.x * b.y - a.y * b.x + a.z * b.w};
    return q;
}

/* v' = q v q*, with v written as the quaternion (0, v). */
static quat rotate(quat q, double x, double y, double z)
{
    quat v = {0.0, x, y, z}, conjugate = {q.w, -q.x, -q.y, -q.z};
    return qmul(qmul(q, v), conjugate);
}

/* Along the sphere of unit quaternions, from a at t = 0 to b at t = 1. */
static quat slerp(quat a, quat b, double t)
{
    double angle = acos(a.w * b.w + a.x * b.x + a.y * b.y + a.z * b.z);
    double wa = sin((1 - t) * angle) / sin(angle), wb = sin(t * angle) / sin(angle);
    quat q = {wa * a.w + wb * b.w, wa * a.x + wb * b.x, wa * a.y + wb * b.y, wa * a.z + wb * b.z};
    return q;
}

int main(void)
{
    mat3 r = attitude(10, 20, 30);
    printf("R = Rz(30) Ry(20) Rx(10):\n");
    for (int i = 0; i < 3; i++)
        printf("  [%8.4f %8.4f %8.4f]\n", tidy(r.m[i][0]), tidy(r.m[i][1]), tidy(r.m[i][2]));
    double roll = atan2(r.m[2][1], r.m[2][2]) * 180 / PI;
    double pitch = atan2(-r.m[2][0], sqrt(r.m[0][0] * r.m[0][0] + r.m[1][0] * r.m[1][0])) * 180 / PI;
    double yaw = atan2(r.m[1][0], r.m[0][0]) * 180 / PI;
    printf("angles read back from R: roll %.4f, pitch %.4f, yaw %.4f\n", roll, pitch, yaw);
    const int pitches[] = {80, 89, 90};
    for (int k = 0; k < 3; k++)
        printf("pitch %d: roll 30, yaw 10 and roll 50, yaw 30 differ by up to %.4f\n", pitches[k],
               difference(attitude(30, pitches[k], 10), attitude(50, pitches[k], 30)));
    printf("at pitch 90 only roll - yaw matters: a degree of freedom is lost, which is gimbal lock\n");
    quat qz = quaternion(0.0, 0.0, 1.0, 90), v = rotate(qz, 1.0, 0.0, 0.0);
    printf("q for 90 degrees about z: (%.4f, %.4f, %.4f, %.4f); q v q* turns (1, 0, 0) to (%.4f, %.4f, %.4f)\n", qz.w,
           qz.x, qz.y, qz.z, tidy(v.x), tidy(v.y), tidy(v.z));
    quat qx = quaternion(1.0, 0.0, 0.0, 90);
    quat both = qmul(qx, qz); /* first about z, then about x: the later rotation goes on the left */
    v = rotate(both, 1.0, 0.0, 0.0);
    mat3 m = multiply(axis_matrix(0, 90), axis_matrix(2, 90));
    printf("90 about z, then 90 about x: qx qz gives (%.4f, %.4f, %.4f), Rx Rz gives (%.4f, %.4f, %.4f)\n", tidy(v.x),
           tidy(v.y), tidy(v.z), tidy(m.m[0][0]), tidy(m.m[1][0]), tidy(m.m[2][0]));
    double length = sqrt(both.w * both.w + both.x * both.x + both.y * both.y + both.z * both.z);
    printf("qx qz = (%.4f, %.4f, %.4f, %.4f), length %.6f\n", both.w, both.x, both.y, both.z, length);
    quat one = {1.0, 0.0, 0.0, 0.0};
    for (int k = 0; k <= 4; k++) {
        double t = k * 0.25;
        quat q = slerp(one, qz, t);
        printf("slerp to qz, t = %.2f: (%.4f, %.4f, %.4f, %.4f), %7.4f degrees about z\n", t, q.w, tidy(q.x),
               tidy(q.y), q.z, 2 * acos(q.w) * 180 / PI);
    }
    return 0;
}
