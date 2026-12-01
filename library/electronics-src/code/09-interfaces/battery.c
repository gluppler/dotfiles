/* Battery life with sleep: the average current for each fraction of time awake, the life of a
   CR2032 coin cell, and the point below which the sleep current decides everything. */
#include <stdio.h>

int main(void)
{
    double capacity = 225.0, active = 20.0, sleep = 0.005; /* mAh, and mA awake and asleep */
    printf(" awake        average      life\n");
    const double fractions[] = {0.1, 0.01, 0.001, 0.0001, 0.0};
    for (int k = 0; k < 5; k++) {
        double awake = fractions[k], average = awake * active + (1 - awake) * sleep, hours = capacity / average;
        printf("%6.2f%%  %9.4f uA  %7.0f h, %6.0f days, %5.1f%% of it asleep\n", awake * 100, average * 1000, hours,
               hours / 24, (1 - awake) * sleep / average * 100);
    }
    printf("asleep and awake draw the same charge at D = I_sleep / I_active = %.3f%%: below that, cut the sleep "
           "current\n",
           sleep / active * 100);
    return 0;
}
