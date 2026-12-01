/* Track resistance by counting squares: R = R_s L / w with R_s = rho / t, the voltage it drops
   and the power it wastes, and how much it rises as the copper warms. */
#include <stdio.h>

int main(void)
{
    double rho = 1.72e-8, alpha = 0.00393; /* copper: ohm m, and the rise per degree */
    for (int ounces = 1; ounces <= 2; ounces++) {
        double t = 35e-6 * ounces;
        printf("%d oz copper, %.0f um: R_s = rho / t = %.3f mohm per square\n", ounces, t * 1e6, rho / t * 1000);
    }
    double sheet = rho / 35e-6;
    const double widths[] = {0.15, 0.25, 0.5, 1.0, 3.0};
    const int lengths[] = {30, 100, 100, 100, 50};
    for (int k = 0; k < 5; k++) {
        double squares = lengths[k] / widths[k], r = sheet * squares;
        printf("%4.2f mm by %3d mm: %4.0f squares, %6.1f mohm; at 1 A it drops %.3f V and turns %6.1f mW to heat\n",
               widths[k], lengths[k], squares, r * 1000, r, r * 1000);
    }
    double r = sheet * 100 / 0.25;
    const int rises[] = {10, 20, 40};
    for (int k = 0; k < 3; k++)
        printf("the 0.25 mm track %2d C warmer: %.1f mohm, %.1f%% more\n", rises[k], r * (1 + alpha * rises[k]) * 1000,
               alpha * rises[k] * 100);
    return 0;
}
