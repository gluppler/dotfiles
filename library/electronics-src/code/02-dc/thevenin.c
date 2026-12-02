/* Thevenin and Norton equivalents, maximum power transfer, and a real source's sag. */
#include <stdio.h>

static double parallel(double a, double b) { return a * b / (a + b); }

int main(void)
{
    double vs = 12.0, r1 = 6e3, r2 = 3e3;  /* a divider, seen from across the lower resistor */
    double v_th = vs * r2 / (r1 + r2);     /* the open-circuit voltage */
    double r_th = parallel(r1, r2);        /* with the source zeroed, the battery becomes a wire */
    double i_n = v_th / r_th;              /* the short-circuit current: the Norton source */
    printf("12 V on 6k over 3k: V_th %.3f V, R_th %.0f ohm, I_N %.3f mA, V_oc / I_sc %.0f ohm\n", v_th, r_th,
           i_n * 1e3, v_th / i_n);
    const double loads[] = {500.0, 1e3, 2e3, 4e3, 8e3};
    for (int k = 0; k < 5; k++) {
        double rl = loads[k], i = v_th / (r_th + rl);
        printf("  load %.0f ohm: %.3f V, %.3f mA, %.3f mW, %.0f%% efficient\n", rl, i * rl, i * 1e3,
               i * i * rl * 1e3, rl / (r_th + rl) * 100);
    }
    printf("  the most power, at R_L = R_th: %.3f mW\n", v_th * v_th / (4 * r_th) * 1e3);
    const char *names[] = {"AA cell", "coin cell"};
    const double cells[][3] = {{1.55, 0.15, 1.0}, {3.0, 15.0, 0.03}};
    for (int k = 0; k < 2; k++)
        printf("%s: %.2f V open, %.2f ohm inside; at %.0f mA it gives %.3f V\n", names[k], cells[k][0],
               cells[k][1], cells[k][2] * 1e3, cells[k][0] - cells[k][2] * cells[k][1]);
    double v_oc = 1.55, v = 1.40, amps = 1.0;
    printf("measured %.2f V open and %.2f V at %.1f A: R_int = %.3f ohm\n", v_oc, v, amps, (v_oc - v) / amps);
    return 0;
}
