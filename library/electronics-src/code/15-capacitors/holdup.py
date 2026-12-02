"""Capacitors that store energy. A reservoir after a full-wave rectifier sags between peaks by about
dV = I / (2 f C). Falling from V1 to V2 a capacitor gives up C (V1^2 - V2^2) / 2, which carries a
constant power P for t = C (V1^2 - V2^2) / (2 P), or a constant current I for t = C (V1 - V2) / I.
A supercapacitor cell stands only about 2.7 V, so cells are stacked, and its ESR drops I ESR at once."""
import math

f, load = 50.0, 1.0  # mains frequency, Hz; load current, A
print("reservoir after a full-wave rectifier, 1 A at 50 Hz:")
for c in (2200e-6, 4700e-6, 10000e-6):
    print(f"  {c * 1e6:6.0f} uF: ripple {load / (2 * f * c):.3f} V peak to peak")
power, v1, v2, gap = 100.0, 400.0, 300.0, 0.02  # W, V, V, s
need = 2 * power * gap / (v1 * v1 - v2 * v2)
print(f"to carry {power:.0f} W through a {gap * 1000:.0f} ms gap, falling from {v1:.0f} to {v2:.0f} V: "
      f"C >= {need * 1e6:.1f} uF")
for frac in (0.5, 0.7):
    print(f"discharged to {frac * 100:.0f}% of its voltage, a capacitor has given up {(1 - frac * frac) * 100:.0f}% of its energy")
c, v1, v2, amps = 0.47, 3.3, 1.8, 1e-6  # F, V, V, A: a clock chip kept running
t = c * (v1 - v2) / amps
print(f"0.47 F from 3.3 to 1.8 V at 1 uA keeps a clock running {t / 3600:.1f} hours ({t / 86400:.2f} days)")
cell, each, esr, rail = 2.7, 10.0, 0.02, 5.0  # V, F, Ohm, V
cells = int(math.ceil(rail / cell))
print(f"a {rail:.1f} V stack needs {cells} cells of {cell:.1f} V: {each / cells:.1f} F with {esr * cells * 1000:.0f} mOhm")
for amps in (1.0, 10.0):
    drop = amps * esr * cells
    t = each / cells * (rail - drop - 3.0) / amps
    print(f"  {amps:4.1f} A: {drop:.2f} V lost at once, then {t:.2f} s before the rail reaches 3.0 V")
