"""Transformers. An ideal transformer with N1 and N2 turns gives V2 = V1 N2 / N1 and I2 = I1 N1 / N2,
so a load Z_L looks like (N1 / N2)^2 Z_L from the primary. The flux the core can carry limits the
volts per turn: for a sine, V_rms = 4.44 f N A_e B_peak, and for a square wave the 4.44 becomes 4.
A current transformer gives a secondary current I_p / N into a burden resistor. A flyback
transformer stores L I_pk^2 / 2 in its gap each cycle and so passes P = L I_pk^2 f / 2."""
import math

print(f"230 V to 12 V: turns ratio {230 / 12:.2f} to 1")
print(f"an 8 ohm speaker through a 10:1 transformer looks like {8 * 10 ** 2:.0f} ohm")
f, ae, bpk = 50.0, 10e-4, 1.2  # Hz, m^2 (10 cm2 of steel), T
per_volt = 1 / (4.44 * f * ae * bpk)
primary = int(math.ceil(230 * per_volt))
print(f"mains, 50 Hz, 10 cm2 of steel at 1.2 T: {per_volt:.3f} turns a volt, {primary} turns for 230 V")
for regulation in (0.05, 0.10):
    secondary = int(math.ceil(12 * (1 + regulation) * per_volt))
    print(f"  12 V at full load with {regulation * 100:.0f} % regulation: {secondary} turns, "
          f"{secondary / per_volt:.2f} V unloaded")
for fq, area, b in ((100e3, 50e-6, 0.10), (500e3, 50e-6, 0.05)):
    print(f"ferrite, {fq / 1e3:.0f} kHz, 50 mm2 at {b * 1000:.0f} mT: {4.0 * fq * area * b:.2f} V a turn for a "
          f"square wave")
ratio = 1000
for burden in (10.0, 50.0):
    print(f"current transformer 1:{ratio}, 20 A through it, into {burden:.0f} ohm: {20 / ratio * 1000:.0f} mA, "
          f"{20 / ratio * burden:.2f} V")
ell, f = 200e-6, 100e3
for ipk in (1.0, 1.5):
    print(f"flyback, 200 uH at 100 kHz, peak {ipk:.1f} A: {ell * ipk * ipk / 2 * 1e6:.1f} uJ a cycle, "
          f"{ell * ipk * ipk * f / 2:.1f} W")
print(f"for 30 W the peak must reach {math.sqrt(2 * 30 / (ell * f)):.3f} A")
