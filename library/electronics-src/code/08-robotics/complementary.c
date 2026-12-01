/* Tilt from an IMU at 100 Hz: an accelerometer alone, a gyro alone, and the two fused by a
   complementary filter, on simulated readings with noise and a gyro bias. */
#include <math.h>
#include <stdio.h>

static const double PI = 3.14159265358979323846;
static const double DT = 0.01, ALPHA = 0.98, BIAS = 1.5; /* s, the filter weight, the gyro's bias in degrees/s */
static unsigned long long seed = 11;

static double uniform(void)
{
    seed = (seed * 1103515245ULL + 12345ULL) % 2147483648ULL;
    return seed / 2147483648.0;
}

/* Roughly normal, with a standard deviation of 1: three uniform numbers added. */
static double noise(void)
{
    double total = uniform();
    total += uniform();
    total += uniform();
    return (total - 1.5) * 2;
}

static double ease(double t, double a, double b)
{
    double u = fmin(fmax((t - a) / (b - a), 0.0), 1.0);
    return u * u * (3 - 2 * u);
}

/* The true tilt in degrees: up to 30, over to -20 and back to level. */
static double tilt(double t) { return 30 * ease(t, 1, 2.5) - 50 * ease(t, 5, 6.5) + 20 * ease(t, 8, 9.5); }

int main(void)
{
    double gyro = 0.0, fused = 0.0, sq_accel = 0.0, sq_fused = 0.0;
    printf("   t  actual  accel   gyro  fused  (degrees)\n");
    for (int n = 0; n <= 1000; n++) {
        double t = n * DT, actual = tilt(t);
        double rate = (tilt(t + DT) - actual) / DT + BIAS + 0.5 * noise(); /* degrees/s */
        double ay = sin(actual * PI / 180) + 0.05 * noise();                /* gravity, in g, with vibration */
        double az = cos(actual * PI / 180) + 0.05 * noise();
        double accel = atan2(ay, az) * 180 / PI;
        gyro += rate * DT;
        fused = ALPHA * (fused + rate * DT) + (1 - ALPHA) * accel;
        sq_accel += (accel - actual) * (accel - actual);
        sq_fused += (fused - actual) * (fused - actual);
        if (n % 100 == 0)
            printf("%4.1f %7.2f %6.2f %6.2f %6.2f\n", t, actual, accel, gyro, fused);
    }
    printf("accelerometer alone: %.2f degrees RMS off; gyro alone: drifted %.2f degrees; fused: %.2f degrees RMS off\n",
           sqrt(sq_accel / 1001), gyro - tilt(10.0), sqrt(sq_fused / 1001));
    printf("tau = alpha dt / (1 - alpha) = %.3f s\n", ALPHA * DT / (1 - ALPHA));
    return 0;
}
