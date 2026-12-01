/* A bipolar transistor's currents, a saturated switch, and the gain of a common-emitter stage. */
#include <stdio.h>

static const double VT = 0.02585; /* thermal voltage near 27 C */

int main(void)
{
    double beta = 150.0, i_b = 20e-6, i_c = beta * i_b;
    printf("beta %.0f and I_B %.0f uA: I_C %.2f mA, I_E %.2f mA, I_C / I_E %.4f\n", beta, i_b * 1e6, i_c * 1e3,
           (i_c + i_b) * 1e3, i_c / (i_c + i_b));

    /* The page's switch: a 3.3 V pin through 1k drives the base; the collector feeds a red LED from 5 V. */
    double v_in = 3.3, r_b = 1e3, r_c = 150.0;
    i_b = (v_in - 0.7) / r_b;
    i_c = (5.0 - 2.0 - 0.1) / r_c; /* LED 2 V, saturated transistor 0.1 V */
    printf("switch: I_B %.2f mA, I_C %.2f mA, forced gain %.1f; at beta 100 it needs only %.3f mA\n", i_b * 1e3,
           i_c * 1e3, i_c / i_b, i_c / 100 * 1e3);
    printf("  for a forced gain of 10, R_B at most %.0f ohm\n", (v_in - 0.7) / (i_c / 10));

    const double currents[] = {0.1e-3, 1e-3, 5e-3};
    for (int k = 0; k < 3; k++) {
        double gm = currents[k] / VT;
        r_c = 2.5 / currents[k]; /* drops half of a 5 V supply at the operating point */
        printf("I_C %.1f mA: g_m %7.2f mS, R_C %6.0f ohm, A_v %.1f\n", currents[k] * 1e3, gm * 1e3, r_c, -gm * r_c);
    }
    printf("  the gain is the voltage across R_C over V_T, whatever the current\n");
    return 0;
}
