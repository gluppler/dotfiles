"""The diode equation, an LED's series resistor, and a rectifier's ripple."""
import math

BOLTZMANN, CHARGE = 1.380649e-23, 1.602176634e-19
E12 = (10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82)  # standard resistor values in each decade


def thermal_voltage(celsius):
    """V_T = k T / q."""
    return BOLTZMANN * (celsius + 273.15) / CHARGE


def diode_current(v, i_s, n, vt):
    """I = I_S (e^(V / (n V_T)) - 1)."""
    return i_s * (math.exp(v / (n * vt)) - 1)


def diode_voltage(i, i_s, n, vt):
    """The diode equation solved for V."""
    return n * vt * math.log(i / i_s + 1)


def standard_above(r):
    """The smallest E12 value at least r, so the current comes out no larger than asked."""
    decade = 1.0
    while decade * 10 <= r:
        decade *= 10
    for e in E12:
        if e * decade / 10 >= r:
            return e * decade / 10
    return 10 * decade


vt = thermal_voltage(25.0)
print(f"V_T: {vt * 1e3:.2f} mV at 25 C, {thermal_voltage(85.0) * 1e3:.2f} mV at 85 C")
i_s, n = 2.52e-9, 1.752  # a small-signal silicon diode
for v in (0.4, 0.5, 0.6, 0.7):
    print(f"  {v:.1f} V forward: {diode_current(v, i_s, n, vt) * 1e3:9.4f} mA")
for i in (0.1e-3, 1e-3, 10e-3):
    print(f"  {i * 1e3:4.1f} mA needs {diode_voltage(i, i_s, n, vt):.4f} V")
print(f"  each tenfold current adds n V_T ln 10 = {n * vt * math.log(10) * 1e3:.1f} mV")
for supply, vf, amps in ((5.0, 2.0, 10e-3), (3.3, 2.0, 5e-3), (3.3, 3.0, 10e-3)):
    r = (supply - vf) / amps
    std = standard_above(r)
    print(f"LED at {vf:.1f} V from {supply:.1f} V for {amps * 1e3:.0f} mA: {r:.0f} ohm, use {std:.0f} ohm "
          f"for {(supply - vf) / std * 1e3:.2f} mA, {(supply - vf) * (supply - vf) / std * 1e3:.1f} mW in it")
for c in (2200e-6, 4700e-6, 10000e-6):
    print(f"full-wave at 50 Hz, 1 A load, {c * 1e6:.0f} uF: ripple {1.0 / (2 * 50.0 * c):.2f} V")
print(f"for 1 V of ripple at 0.5 A and 60 Hz: C = {0.5 / (2 * 60.0 * 1.0) * 1e6:.0f} uF")
