/* Where a chip's power goes. Charging and discharging the capacitance it switches costs P = a C V^2 f, where
   a C is the capacitance switched each clock; leakage costs V I_leak, and the leakage current climbs steeply with
   the supply. The fastest clock a supply allows follows the alpha-power law, f_max proportional to
   (V - VT)^k / V, so lowering the voltage slows the chip. Energy per clock cycle, P / f, falls with the voltage
   until leakage, spread over ever slower cycles, takes over: there is a voltage of least energy per operation. */
#include <math.h>
#include <stdio.h>

static const double CEFF = 0.5e-9, VT = 0.35, K = 1.3, F1 = 2.8e9;

static double fmax_at(double v) { return F1 * (pow(v - VT, K) / v) / pow(1 - VT, K); }

static double leak(double v) { return 0.08 * exp((v - 1.0) / 0.3); }

int main(void)
{
    const double volts[] = {0.37, 0.40, 0.45, 0.60, 0.80, 1.00, 1.10};
    printf("one core: switched capacitance 0.5 nF, VT 0.35 V, 2.8 GHz at 1.0 V\n");
    printf("  supply    clock    dynamic   leakage    total   per cycle\n");
    for (int i = 0; i < 7; i++) {
        double v = volts[i], f = fmax_at(v);
        double dyn = CEFF * v * v * f, lk = v * leak(v);
        printf("  %.2f V %6.3f GHz %7.3f W %7.4f W %7.3f W %7.1f pJ\n", v, f / 1e9, dyn, lk, dyn + lk,
               (dyn + lk) / f * 1e12);
    }
    double best = 1.0, vbest = 0.0;
    for (int i = 36; i < 111; i++) {
        double v = i / 100.0;
        double e = (CEFF * v * v * fmax_at(v) + v * leak(v)) / fmax_at(v);
        if (e < best) {
            best = e;
            vbest = v;
        }
    }
    printf("least energy per cycle: %.1f pJ at %.2f V, %.3f GHz\n", best * 1e12, vbest, fmax_at(vbest) / 1e9);
    double cycles = 1.2e9, deadline = 1.0, lo = 0.36, hi = 1.10;
    for (int i = 0; i < 50; i++) {
        double mid = (lo + hi) / 2;
        if (fmax_at(mid) < cycles / deadline)
            lo = mid;
        else
            hi = mid;
    }
    double v = hi;
    double slow = cycles * (CEFF * v * v + v * leak(v) / fmax_at(v));
    double busy = cycles / fmax_at(1.0);
    double fast = cycles * (CEFF + leak(1.0) / fmax_at(1.0));
    printf("1.2 billion cycles due in 1 s:\n");
    printf("  slowed to %.3f V and 1.2 GHz: %.3f J\n", v, slow);
    printf("  at 1.0 V, done in %.3f s, then power-gated at 2 mW: %.3f J\n", busy, fast + 0.002 * (deadline - busy));
    printf("  at 1.0 V, then idling with the clock stopped but leaking: %.3f J\n", fast + leak(1.0) * (deadline - busy));
    return 0;
}
