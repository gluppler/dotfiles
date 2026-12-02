/* Servo pulses from a timer; stepper step angle and speed; the half-step coil sequence,
   forwards and in full steps backwards; and microstepping currents. */
#include <math.h>
#include <stdio.h>

static const double PI = 3.14159265358979323846;
static const char *HALF[8] = {"1000", "1100", "0100", "0110", "0010", "0011", "0001", "1001"}; /* coils A B /A /B */

/* Rounding can leave a remainder such as -1e-16 where the answer is zero; show it as zero. */
static double tidy(double x) { return fabs(x) < 1e-9 ? 0.0 : x; }

int main(void)
{
    printf("servo: a 1 MHz timer counting to 20000 gives the 20 ms period\n");
    for (int width = 1000; width <= 2000; width += 250) /* microseconds */
        printf("  compare %d: a %.3f ms pulse, about %5.1f degrees\n", width, width / 1000.0,
               (width - 1500) * 90 / 1000.0);
    int steps = 200;
    printf("stepper: %d steps a revolution, %.1f degrees a step\n", steps, 360.0 / steps);
    const int runs[4][2] = {{200, 1}, {1000, 1}, {1000, 16}, {6400, 16}};
    for (int k = 0; k < 4; k++)
        printf("  %4d steps/s, m = %2d microsteps: %6.2f rpm\n", runs[k][0], runs[k][1],
               60.0 * runs[k][0] / (steps * runs[k][1]));
    for (int k = 0; k < 8; k++)
        printf("half step %d: A B /A /B = %s, %s\n", k, HALF[k], k % 2 ? "two coils" : "one coil");
    int phase = 1;
    printf("full steps backwards from 1100:");
    for (int k = 0; k < 4; k++) {
        phase = (phase + 6) % 8; /* back two half steps: full steps skip the one-coil states */
        printf(" %s", HALF[phase]);
    }
    printf("\n");
    for (int k = 0; k <= 8; k++) { /* eighth steps from one full step to the next: 0 to 90 electrical degrees */
        double angle = k * 90 / 8.0;
        double ia = cos(angle * PI / 180), ib = sin(angle * PI / 180); /* at 1 A */
        printf("  microstep %d: theta_e %5.2f, I_A %.4f A, I_B %.4f A, |I| %.4f A\n", k, angle, tidy(ia), ib,
               sqrt(ia * ia + ib * ib));
    }
    return 0;
}
