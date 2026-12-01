/* Kirchhoff's laws checked: the currents at a node, and the voltages round a loop. */
#include <math.h>
#include <stdio.h>

/* Rounding can leave a remainder such as -4e-16 where the answer is zero; show it as zero. */
static double tidy(double x) { return fabs(x) < 1e-9 ? 0.0 : x; }

int main(void)
{
    /* Currents into one node, in milliamperes: positive flows in, negative flows out. */
    double node[] = {3.0, -1.0, -2.0}, total = 0.0;
    for (int k = 0; k < 3; k++)
        total += node[k];
    printf("node: %.1f mA in, %.1f mA and %.1f mA out, signed sum %.3f mA\n", node[0], -node[1], -node[2],
           tidy(total));

    /* A 9 V battery driving 1k, 2k and 3k in series: one loop, one current. */
    double battery = 9.0, resistors[] = {1000.0, 2000.0, 3000.0}, total_r = 0.0;
    for (int k = 0; k < 3; k++)
        total_r += resistors[k];
    double current = battery / total_r;
    printf("loop: %.3f mA through %.0fk\n", current * 1e3, total_r / 1000);
    double potential = battery;
    printf("  the battery lifts the walk to %.3f V\n", potential);
    for (int k = 0; k < 3; k++) {
        double drop = current * resistors[k];
        potential -= drop;
        printf("  R%d, %.0fk, drops %.3f V, leaving %.3f V\n", k + 1, resistors[k] / 1000, drop, tidy(potential));
    }
    printf("  back at the start at %.3f V: the rises and drops sum to zero\n", tidy(potential));
    return 0;
}
