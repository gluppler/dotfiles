/* The fastest clock between two flip-flops, and the hold-time check. */
#include <stdio.h>

int main(void)
{
    double t_cq = 5.0, t_su = 2.0; /* ns: clock to output, and setup time */
    const double delays[] = {3.0, 8.0, 20.0, 43.0};
    for (int k = 0; k < 4; k++) {
        double period = t_cq + delays[k] + t_su;
        printf("logic delay %4.1f ns: period at least %4.1f ns, f_max %6.1f MHz\n", delays[k], period, 1e3 / period);
    }
    const char *names[] = {"slow flip-flops", "fast flip-flops, a wire between", "the same with a buffer added"};
    const double cases[][3] = {{5.0, 0.0, 1.0}, {0.3, 0.0, 0.5}, {0.3, 0.4, 0.5}}; /* t_cq, t_pd,min, t_h */
    for (int k = 0; k < 3; k++) {
        double sum = cases[k][0] + cases[k][1];
        printf("%s: t_cq + t_pd,min = %.1f ns against t_h %.1f ns, hold %s\n", names[k], sum, cases[k][2],
               sum >= cases[k][2] ? "met" : "violated");
    }
    return 0;
}
