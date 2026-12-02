/* Charging a small LiPo cell through an MCP73831, whose PROG resistor sets the current,
   I = 1000 V / R_PROG. Then a simple cell, a voltage rising in a straight line from 3.0 V empty
   to 4.2 V full behind 1 ohm of resistance, charged a second at a time: constant current until
   the charger's 4.2 V limit, then constant voltage until the current falls to a tenth. */
#include <stdio.h>

int main(void)
{
    const int resistors[] = {2000, 4700, 6800, 10000, 20000};
    for (int k = 0; k < 5; k++)
        printf("R_PROG %4.1f k: %5.1f mA\n", resistors[k] / 1000.0, 1000.0 / resistors[k] * 1000);
    double capacity = 0.150;          /* Ah: a 150 mAh cell */
    double target = capacity * 1.0;   /* 1C */
    printf("for 1C on a %.0f mAh cell: R_PROG = %.0f ohms; fit 6.8k, %.1f mA\n", capacity * 1000, 1000 / target,
           1000 / 6800.0 * 1000);
    double setting = 1000 / 6800.0, resistance = 1.0, soc = 0.1;
    int t = 0, switched = 0;
    for (;;) {
        double ocv = 3.0 + 1.2 * soc; /* the cell's own voltage */
        double current = setting;
        if (ocv + current * resistance > 4.2) { /* the charger holds 4.2 V at the cell */
            current = (4.2 - ocv) / resistance;
            if (switched == 0)
                switched = t;
        }
        if (current < setting / 10)
            break;
        if (t % 600 == 0)
            printf("%3d min: cell %.3f V, %5.1f mA, %4.1f%% charged, %s\n", t / 60, ocv + current * resistance,
                   current * 1000, soc * 100, switched == 0 ? "constant current" : "constant voltage");
        soc += current / (capacity * 3600); /* one second's charge */
        t++;
    }
    printf("constant voltage from %.1f min; the current fell to a tenth at %.1f min, %.1f%% charged\n", switched / 60.0,
           t / 60.0, soc * 100);
    return 0;
}
