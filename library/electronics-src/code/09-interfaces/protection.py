"""An input series resistor: the least that keeps the clamp diode's current within 1 mA, the
standard value above it, the power it takes, and the filter it makes with the pin."""
import math

E12 = (10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82)


def e12_up(ohms):
    """The smallest E12 value, from 10 ohms up, that is at least `ohms`."""
    decade = 1
    while True:
        for e in E12:
            if e * decade >= ohms:
                return e * decade
        decade *= 10


clamp = 0.001  # A the clamp diode may carry
for vin, vdd in ((12, 3.3), (24, 3.3), (12, 5.0), (48, 5.0)):
    least = (vin - vdd - 0.3) / clamp
    fit = e12_up(least)
    current = (vin - vdd - 0.3) / fit
    print(f"{vin:2d} V into a {vdd:.1f} V pin: at least {least:5.0f} ohms, fit {fit:5d}: {current * 1000:.2f} mA, "
          f"{current * current * fit * 1000:5.2f} mW; with 10 pF of pin, a cutoff of {1 / (2 * math.pi * fit * 10e-12) / 1e6:.2f} MHz")
