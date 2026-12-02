"""Ohm's law, the power a resistor turns into heat, and the resistance of a conductor."""
import math

RHO_COPPER = 1.68e-8  # resistivity of copper, ohm metres


def ohm(volts, ohms):
    """Current, conductance and power for a voltage across a resistance."""
    amps = volts / ohms
    return amps, 1 / ohms, volts * amps


def conductor(rho, length, area):
    """R = rho L / A."""
    return rho * length / area


for volts, ohms, rating in ((5.0, 220.0, 0.25), (3.3, 1000.0, 0.125), (12.0, 4.7, 0.25)):
    amps, siemens, watts = ohm(volts, ohms)
    verdict = "fine" if watts < rating else "too much"
    print(f"{volts:.1f} V across {ohms:.1f} ohm: {amps * 1e3:.2f} mA, G {siemens * 1e3:.3f} mS, "
          f"{watts * 1e3:.1f} mW, {verdict} for a {rating:.3f} W part")
amps, ohms = 0.5, 10.0
volts = amps * ohms
print(f"{amps:.1f} A in {ohms:.0f} ohm: V I {volts * amps:.3f} W, I^2 R {amps * amps * ohms:.3f} W, "
      f"V^2 / R {volts * volts / ohms:.3f} W")
radius = 0.1e-3
for name, length, area in (("1 m of 0.5 mm^2 wire", 1.0, 0.5e-6),
                           ("1 m of 0.2 mm diameter wire", 1.0, math.pi * radius * radius),
                           ("10 cm trace, 0.25 mm wide and 35 um thick", 0.1, 0.25e-3 * 35e-6)):
    print(f"{name}: {conductor(RHO_COPPER, length, area) * 1e3:.1f} mohm")
