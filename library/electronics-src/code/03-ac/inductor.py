"""An inductor's voltage and energy, the RL current rise, and an ideal transformer."""
import math

l, di, dt = 10e-3, 0.1, 1e-6
print(f"10 mH whose {di * 1e3:.0f} mA stops in {dt * 1e6:.0f} us: v = L di/dt = {l * di / dt:.0f} V")
v, r, l = 12.0, 10.0, 100e-3
tau = l / r
print(f"12 V across 10 ohm and 100 mH: tau = {tau * 1e3:.0f} ms, current heads for {v / r:.2f} A")
for n in range(1, 6):
    t = n * tau
    i = v / r * (1 - math.exp(-t / tau))
    print(f"  t = {n} tau: {i:.4f} A, storing {0.5 * l * i * i * 1e3:.2f} mJ")
for vp, vs, load in ((230.0, 12.0, 4.0), (120.0, 5.0, 1.0)):
    n = vp / vs  # turns ratio N_p / N_s
    i_s = vs / load
    print(f"{vp:.0f} V to {vs:.0f} V: {n:.2f} turns to 1; {i_s:.2f} A out takes {i_s / n * 1e3:.1f} mA in; "
          f"the {load:.0f} ohm load looks like {n * n * load:.0f} ohm")
n = 10.0
print(f"an 8 ohm speaker through a {n:.0f}:1 transformer looks like {n * n * 8:.0f} ohm")
