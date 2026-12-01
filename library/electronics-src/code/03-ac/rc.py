"""An RC circuit charging and discharging, step by time constant, and the time to reach a threshold."""
import math

r, c, v = 10e3, 100e-6, 5.0
tau = r * c
print(f"10k and 100 uF from {v:.0f} V: tau = {tau:.2f} s, first current {v / r * 1e3:.2f} mA")
for n in range(1, 6):
    t = n * tau
    fall = math.exp(-t / tau)
    up = v * (1 - fall)
    print(f"  t = {n} tau: charged to {up:.3f} V ({up / v * 100:.1f}%), "
          f"{v * fall:.3f} V left discharging ({fall * 100:.1f}%), current {v / r * fall * 1e3:.4f} mA")
for vth in (1.0, 2.5, 4.0):
    # Solve v (1 - e^(-t/tau)) = vth for t.
    print(f"  reaches {vth:.1f} V after {-tau * math.log(1 - vth / v):.3f} s")
