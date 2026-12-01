/* Two hazards at a chip's pins. Static: the human body model discharges 100 pF through 1.5 kohm into a pin,
   a peak of V / (R + r) decaying with tau = (R + r) C; the on-chip clamp, of resistance r, carries it and
   absorbs about I^2 r tau / 2. Ground bounce: an output charging C through V in a rise time tr draws a current
   whose slope is at least 4 C V / tr^2, and N outputs switching together through a ground path of
   inductance L lift the chip's ground by L N di/dt. */
#include <stdio.h>

int main(void)
{
    const double c = 100e-12, r = 1500.0;
    const double clamps[] = {1.0, 4.0}, kvs[] = {2000.0, 4000.0, 8000.0};
    for (int i = 0; i < 2; i++)
        for (int j = 0; j < 3; j++) {
            double clamp = clamps[i], volts = kvs[j];
            double ip = volts / (r + clamp), tau = (r + clamp) * c;
            printf("HBM %.0f kV, clamp %.0f ohm: peak %.2f A, tau %.0f ns, pin %.1f V past the rail, %.2f uJ in the clamp\n",
                   volts / 1000, clamp, ip, tau * 1e9, ip * clamp, ip * ip * clamp * tau / 2 * 1e6);
        }
    const double cl = 15e-12, v = 3.3;
    printf("ground bounce, outputs into 15 pF at 3.3 V; logic LOW is guaranteed only below 0.8 V\n");
    const char *names[] = {"QFP, 4 ground pins of 5 nH", "QFN, 6 ground pins of 1.5 nH", "BGA, 16 ground balls of 0.8 nH",
                           "QFP with edges slowed to 4 ns"};
    const double pins[] = {4, 6, 16, 4}, lpin[] = {5e-9, 1.5e-9, 0.8e-9, 5e-9}, tr[] = {2e-9, 2e-9, 2e-9, 4e-9};
    const int outs[] = {8, 16, 32};
    for (int i = 0; i < 4; i++) {
        double didt = 4 * cl * v / (tr[i] * tr[i]);
        printf("  %-31s", names[i]);
        for (int j = 0; j < 3; j++)
            printf("%4d out %5.2f V", outs[j], lpin[i] / pins[i] * outs[j] * didt);
        printf("\n");
    }
    return 0;
}
