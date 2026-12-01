"""Small capacitors and inductors on a line: how big a dip, how much delay, and loaded impedance."""
import math


def shunt_c(z0, c, rise):
    """A capacitor partway along a line: time constant of the dip (also the delay it adds) and the limit."""
    tau = z0 * c / 2
    return tau, 4e-12 * rise / 1e-9             # limit: C in pF below 4 x rise time in ns


def series_l(z0, l, rise):
    tau = l / (2 * z0)
    return tau, 10e-9 * rise / 1e-9             # limit: L in nH below 10 x rise time in ns


def loaded(z0, delay, c_line, c_load, spacing):
    """Equal loads every 'spacing' metres lower the impedance and slow the line."""
    ratio = math.sqrt(1 + c_load / (c_line * spacing))
    return z0 / ratio, delay * ratio


z0, rise = 50.0, 0.5e-9
tau, limit = shunt_c(z0, 2e-12, rise)
print(f"2 pF partway along a {z0:.0f} ohm line, {rise * 1e12:.0f} ps edge: tau {tau * 1e12:.0f} ps, "
      f"delay added {tau * 1e12:.0f} ps, limit {limit * 1e12:.1f} pF")
tau, limit = series_l(z0, 3e-9, rise)
print(f"3 nH in series: tau {tau * 1e12:.0f} ps, limit {limit * 1e9:.1f} nH")
z, d = loaded(z0, 6.03e-9, 120e-12, 3e-12, 0.025)
print(f"3 pF every 25 mm on a line with 120 pF/m: Z0 falls to {z:.1f} ohm, "
      f"delay rises to {d * 1e9:.2f} ns/m")
