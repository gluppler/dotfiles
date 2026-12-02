/* A quadrature decoder: the lookup table generated from the state sequence, a shaft turning
   forwards then backwards with one missed edge, and speed from the count. */
#include <stdio.h>

static const double PI = 3.14159265358979323846;

/* A and B turning forwards: A leads B by a quarter cycle. */
static const int SEQUENCE[4][2] = {{0, 0}, {1, 0}, {1, 1}, {0, 1}};

static const char *bits2(int x) { return (const char *[]){"00", "01", "10", "11"}[x]; }

int main(void)
{
    /* Previous AB in bits 3 and 2, new AB in bits 1 and 0: +1 forwards, -1 backwards, 0 otherwise. */
    int step[16] = {0};
    for (int k = 0; k < 4; k++) {
        int a = SEQUENCE[k][0], b = SEQUENCE[k][1], na = SEQUENCE[(k + 1) % 4][0], nb = SEQUENCE[(k + 1) % 4][1];
        step[a << 3 | b << 2 | na << 1 | nb] = 1;
        step[na << 3 | nb << 2 | a << 1 | b] = -1;
    }
    printf("step[16] = {");
    for (int k = 0; k < 16; k++)
        printf("%s%d", k ? ", " : "", step[k]);
    printf("}\n");
    /* Ten edges forwards, six back, a jump of two places (an edge missed), and two more forwards. */
    int moves[19];
    for (int k = 0; k < 19; k++)
        moves[k] = k < 10 ? 1 : k < 16 ? -1 : k == 16 ? 2 : 1;
    int place = 0, count = 0, errors = 0, last = 0;
    for (int k = 0; k < 19; k++) {
        place = (place + moves[k] + 4) % 4;
        int now = SEQUENCE[place][0] << 1 | SEQUENCE[place][1];
        count += step[last << 2 | now];
        int missed = (last ^ now) == 3; /* both lines changed at once: the table cannot say which way */
        errors += missed;
        printf("%s -> %s: step %2d, count %2d%s\n", bits2(last), bits2(now), step[last << 2 | now], count,
               missed ? ", an edge missed" : "");
        last = now;
    }
    printf("errors: %d\n", errors);
    double counts = 1440, dt = 0.01; /* counts a revolution (360 lines, four edges each), and the sampling period */
    printf("96 counts in 10 ms: omega = 2 pi dn / (N dt) = %.3f rad/s, %.0f rpm\n", 2 * PI * 96 / (counts * dt),
           96 / (counts * dt) * 60);
    printf("slowly, 3 counts in 10 ms reads %.3f rad/s; timing 3.2 ms between edges reads %.3f rad/s\n",
           2 * PI * 3 / (counts * dt), 2 * PI / (counts * 0.0032));
    return 0;
}
