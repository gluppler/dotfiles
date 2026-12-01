"""Thermal noise, v = sqrt(4 k T R B), the same for every resistor of one value whatever it is made
of; and current noise, which flows only while a direct voltage is across the part and is rated as a
noise index in dB: microvolts of noise per volt of DC, in each decade of frequency."""
import math

k, T = 1.380649e-23, 300.0  # Boltzmann's constant, J/K; and room temperature, K
print("thermal noise at 300 K, as a voltage in series or a current in parallel:")
for r in (50.0, 1e3, 10e3, 100e3, 1e6):
    density = math.sqrt(4 * k * T * r)
    print(f"  {r:9.0f} ohm: {density * 1e9:7.3f} nV/rtHz, {math.sqrt(4 * k * T / r) * 1e12:7.3f} pA/rtHz, "
          f"{density * math.sqrt(20e3) * 1e6:7.3f} uV rms over 20 kHz")
volts, r, f1, f2 = 10.0, 100e3, 10.0, 10e3
decades = math.log10(f2 / f1)
thermal = math.sqrt(4 * k * T * r * (f2 - f1))
print(f"100 kohm with {volts:.0f} V across it, {f1:.0f} Hz to {f2:.0f} Hz, {decades:.0f} decades: "
      f"thermal noise {thermal * 1e6:.3f} uV rms")
for kind, index in (("thick film", -10.0), ("thin film", -30.0), ("metal foil", -40.0)):
    per = 10 ** (index / 20)  # uV of noise per V of DC, per decade
    excess = per * 1e-6 * volts * math.sqrt(decades)
    total = math.sqrt(thermal * thermal + excess * excess)
    print(f"  {kind:10s}, index {index:.0f} dB = {per:.4f} uV/V: current noise {excess * 1e6:.3f} uV, "
          f"total {total * 1e6:.3f} uV rms")
