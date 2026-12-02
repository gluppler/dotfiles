/* Points between frames in two dimensions: rotation, homogeneous transforms, chains of them,
   the inverse as a transpose, and why the order of transforms matters. */
#include <math.h>
#include <stdio.h>

static const double PI = 3.14159265358979323846;

typedef struct { double m[3][3]; } mat3;

/* Rounding can leave a remainder such as -1e-16 where the answer is zero; show it as zero. */
static double tidy(double x) { return fabs(x) < 1e-9 ? 0.0 : x; }

/* The homogeneous transform of a frame turned by `degrees` and moved by (tx, ty). */
static mat3 transform(double degrees, double tx, double ty)
{
    double a = degrees * PI / 180, c = cos(a), s = sin(a);
    mat3 t = {{{c, -s, tx}, {s, c, ty}, {0.0, 0.0, 1.0}}};
    return t;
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

/* [x0, y0, 1] = T [x1, y1, 1] */
static void apply(mat3 t, double x, double y, double *ox, double *oy)
{
    *ox = t.m[0][0] * x + t.m[0][1] * y + t.m[0][2];
    *oy = t.m[1][0] * x + t.m[1][1] * y + t.m[1][2];
}

/* R^-1 = R^T, and the move undone in the turned frame: -R^T t. */
static mat3 inverse(mat3 t)
{
    double tx = t.m[0][2], ty = t.m[1][2];
    mat3 out = {{{t.m[0][0], t.m[1][0], -(t.m[0][0] * tx + t.m[1][0] * ty)},
                 {t.m[0][1], t.m[1][1], -(t.m[0][1] * tx + t.m[1][1] * ty)},
                 {0.0, 0.0, 1.0}}};
    return out;
}

static void show(const char *name, mat3 t)
{
    printf("%s\n", name);
    for (int i = 0; i < 3; i++)
        printf("  [%8.4f %8.4f %8.4f]\n", tidy(t.m[i][0]), tidy(t.m[i][1]), tidy(t.m[i][2]));
}

int main(void)
{
    double x, y;
    for (int degrees = 0; degrees <= 90; degrees += 30) {
        apply(transform(degrees, 6, 2), 3, 1, &x, &y);
        printf("body frame at (6, 2) turned %2d degrees: body point (3, 1) is world (%.4f, %.4f)\n", degrees, tidy(x),
               tidy(y));
    }
    mat3 t01 = transform(90, 4, 0);  /* frame 1 in the world: turned 90 degrees, at (4, 0) */
    mat3 t12 = transform(-45, 2, 0); /* frame 2 in frame 1: turned -45 degrees, 2 along frame 1's x axis */
    mat3 t02 = multiply(t01, t12);
    show("0T2 = 0T1 1T2:", t02);
    apply(t02, 1, 0, &x, &y);
    printf("frame 2's point (1, 0) in the world: (%.4f, %.4f)\n", tidy(x), tidy(y));
    double bx, by;
    apply(inverse(t02), x, y, &bx, &by);
    printf("and back through the inverse: (%.4f, %.4f)\n", tidy(bx), tidy(by));
    show("T T^-1:", multiply(t02, inverse(t02)));
    mat3 turn = transform(90, 0, 0), move = transform(0, 2, 0);
    double x1, y1, x2, y2;
    apply(multiply(move, turn), 1, 0, &x1, &y1);
    apply(multiply(turn, move), 1, 0, &x2, &y2);
    printf("(1, 0) turned 90 degrees, then moved 2 along x: (%.4f, %.4f)\n", tidy(x1), tidy(y1));
    printf("(1, 0) moved 2 along x, then turned 90 degrees: (%.4f, %.4f)\n", tidy(x2), tidy(y2));
    return 0;
}
