/* Dies per wafer, yield and cost. A round wafer of diameter d holds about N = pi (d/2)^2 / A - pi d / sqrt(2 A)
   dies of area A; the second term counts the partial dies lost round the edge. Random defects, D0 per unit area,
   spoil dies. With defects that cluster, the yield is Y = (1 + D0 A / alpha)^-alpha with alpha about 2; the
   Poisson model, which assumes no clustering, gives the lower Y = exp(-D0 A). Each good die costs the wafer's
   price over N Y, so the cost of a die grows faster than its area. Moore's law: the transistors on a chip
   doubled about every two years, N(t) = N0 2^((t - t0) / 2). */
#include <math.h>
#include <stdio.h>

static const double PI = 3.14159265358979323846;

int main(void)
{
    const double d = 300.0, wafer = 17000.0, d0 = 0.001;
    const double areas[] = {25.0, 100.0, 200.0, 400.0, 800.0};
    double cost[5];
    printf("300 mm wafer costing 17000 dollars, 0.1 defects per square cm:\n");
    printf("    area   dies   yield  Poisson   good dies   dollars per good die\n");
    for (int i = 0; i < 5; i++) {
        double area = areas[i];
        int dies = (int)(PI * pow(d / 2, 2) / area - PI * d / sqrt(2 * area));
        double y = pow(1 + d0 * area / 2, -2);
        double poisson = exp(-d0 * area);
        double good = dies * y;
        cost[i] = wafer / good;
        printf("  %4.0f mm2 %5d %6.1f %% %6.1f %% %10.1f %10.2f\n", area, dies, y * 100, poisson * 100, good,
               wafer / good);
    }
    double mono = (cost[4] + 120) / 0.99;
    double chiplets = (4 * cost[2] + 260) / 0.97;
    printf("one 800 mm2 die in a $120 package, 99 %% assembly yield: %.2f dollars\n", mono);
    printf("four tested 200 mm2 chiplets in a $260 package, 97 %% assembly yield: %.2f dollars\n", chiplets);
    printf("Moore's law, doubling every two years from 2300 transistors in 1971:\n");
    for (int year = 1971; year <= 2021; year += 10)
        printf("  %d: %.0f\n", year, 2300 * pow(2, (year - 1971) / 2.0));
    return 0;
}
