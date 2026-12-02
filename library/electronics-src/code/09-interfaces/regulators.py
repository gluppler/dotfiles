"""Regulators: a linear regulator's heat and efficiency; a synchronous buck converter run step by
step through its switching cycles, against D V_in and the ripple formulas; and boost duty cycles."""
vin, vout, load = 12.0, 3.3, 1.0
print(f"linear, {vin:.0f} V to {vout:.1f} V at {load:.0f} A: {(vin - vout) * load:.1f} W of heat, "
      f"{vout / vin * 100:.1f}% efficient")
fs, inductor, capacitor, resistor = 500e3, 10e-6, 100e-6, 3.3  # 500 kHz, 10 uH, 100 uF, a 1 A load
d = vout / vin
steps = 40                     # time steps in each switching period
on = int(d * steps + 0.5)      # steps with the switch on: 11, so D = 0.275 exactly
dt = 1 / fs / steps
il = vc = 0.0
print(f"buck at D = {on / steps:.3f}, from rest:")
for period in range(1, 4001):
    low, high, v_low, v_high, total = 1e9, -1e9, 1e9, -1e9, 0.0
    for k in range(steps):
        vsw = vin if k < on else 0.0          # the switch node: V_in, or ground through the lower switch
        il += (vsw - vc) / inductor * dt      # L di/dt = v_sw - v_out
        vc += (il - vc / resistor) / capacitor * dt  # C dv/dt = i_L - v_out / R
        low, high = min(low, il), max(high, il)
        v_low, v_high = min(v_low, vc), max(v_high, vc)
        total += vc
    if period in (50, 250, 500, 1000, 2000, 4000):
        print(f"  after {period * 2 / 1000:3.1f} ms: V_out {total / steps:.4f} V, inductor current {low:.4f} to {high:.4f} A")
print(f"settled: V_out {total / steps:.4f} V against D V_in = {on / steps * vin:.4f} V")
print(f"inductor ripple {high - low:.4f} A against (V_in - V_out) D / (f_s L) = {(vin - vout) * d / (fs * inductor):.4f} A")
print(f"output ripple {(v_high - v_low) * 1000:.3f} mV against dI / (8 f_s C) = "
      f"{(high - low) / (8 * fs * capacitor) * 1000:.3f} mV")
for target in (5.0, 9.0, 12.0):
    print(f"boost from a 3.7 V cell to {target:4.1f} V: D = 1 - V_in / V_out = {1 - 3.7 / target:.3f}")
