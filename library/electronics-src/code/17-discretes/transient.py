"""Short pulses. The die and its package store heat, so a pulse too short to warm them through raises
the junction far less than the same power held steady. Datasheets plot this as a transient thermal
impedance and often give it as resistances and time constants: Z(t) = sum Ri (1 - exp(-t / taui)).
A single pulse of power P lasting t raises the junction by P Z(t). For a train of such pulses at duty
cycle D, a common approximation is Z = D thJC + (1 - D) Z(t)."""
import math

rs, taus = (0.15, 0.35, 0.50), (1e-4, 3e-3, 5e-2)  # C/W and s: a part in TO-220 with thJC = 1.0 C/W


def z(t):
    total = 0.0
    for r, tau in zip(rs, taus):
        total += r * (1 - math.exp(-t / tau))
    return total


print("transient thermal impedance, 1.0 C/W held steady:")
for t in (1e-5, 1e-4, 1e-3, 1e-2, 1e-1, 1.0):
    print(f"  {t * 1e3:8.2f} ms: {z(t):.4f} C/W")
tc, tjmax = 75.0, 175.0
print("the largest single pulse with the case at 75 C:")
for t in (1e-4, 1e-3, 1e-2):
    print(f"  {t * 1e3:6.2f} ms: {(tjmax - tc) / z(t):7.1f} W")
print(f"  held steady: {(tjmax - tc) / 1.0:7.1f} W")
print("100 W pulses of 1 ms, case at 75 C:")
for d in (0.0, 0.1, 0.5):
    zz = d * 1.0 + (1 - d) * z(1e-3)
    print(f"  duty {d:.1f}: rise {100 * zz:5.1f} C, junction {tc + 100 * zz:5.1f} C")
