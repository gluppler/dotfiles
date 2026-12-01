"""Where a chip's power goes. Charging and discharging the capacitance it switches costs P = a C V^2 f, where
a C is the capacitance switched each clock; leakage costs V I_leak, and the leakage current climbs steeply with
the supply. The fastest clock a supply allows follows the alpha-power law, f_max proportional to
(V - VT)^k / V, so lowering the voltage slows the chip. Energy per clock cycle, P / f, falls with the voltage
until leakage, spread over ever slower cycles, takes over: there is a voltage of least energy per operation."""
import math

ceff, vt, k, f1 = 0.5e-9, 0.35, 1.3, 2.8e9


def fmax(v):
    return f1 * ((v - vt) ** k / v) / (1 - vt) ** k


def leak(v):
    return 0.08 * math.exp((v - 1.0) / 0.3)


print("one core: switched capacitance 0.5 nF, VT 0.35 V, 2.8 GHz at 1.0 V")
print("  supply    clock    dynamic   leakage    total   per cycle")
for v in (0.37, 0.40, 0.45, 0.60, 0.80, 1.00, 1.10):
    f = fmax(v)
    dyn, lk = ceff * v * v * f, v * leak(v)
    print(f"  {v:.2f} V {f / 1e9:6.3f} GHz {dyn:7.3f} W {lk:7.4f} W {dyn + lk:7.3f} W {(dyn + lk) / f * 1e12:7.1f} pJ")
best, vbest = 1.0, 0.0
for i in range(36, 111):
    v = i / 100
    e = (ceff * v * v * fmax(v) + v * leak(v)) / fmax(v)
    if e < best:
        best, vbest = e, v
print(f"least energy per cycle: {best * 1e12:.1f} pJ at {vbest:.2f} V, {fmax(vbest) / 1e9:.3f} GHz")
cycles, deadline = 1.2e9, 1.0
lo, hi = 0.36, 1.10
for _ in range(50):
    mid = (lo + hi) / 2
    if fmax(mid) < cycles / deadline:
        lo = mid
    else:
        hi = mid
v = hi
slow = cycles * (ceff * v * v + v * leak(v) / fmax(v))
busy = cycles / fmax(1.0)
fast = cycles * (ceff + leak(1.0) / fmax(1.0))
print(f"1.2 billion cycles due in 1 s:")
print(f"  slowed to {v:.3f} V and 1.2 GHz: {slow:.3f} J")
print(f"  at 1.0 V, done in {busy:.3f} s, then power-gated at 2 mW: {fast + 0.002 * (deadline - busy):.3f} J")
print(f"  at 1.0 V, then idling with the clock stopped but leaking: {fast + leak(1.0) * (deadline - busy):.3f} J")
