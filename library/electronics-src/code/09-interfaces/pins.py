"""An LED's series resistor from a pin, rounded up to a standard value; and pull-up resistors:
the smallest a pin can pull low, the rise time on a bus, and the current drawn while low."""

E12 = (10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82)


def e12_up(ohms):
    """The smallest E12 value, from 10 ohms up, that is at least `ohms`."""
    decade = 1
    while True:
        for e in E12:
            if e * decade >= ohms:
                return e * decade
        decade *= 10


for supply, colour, vf, ma in ((3.3, "red", 2.0, 5), (3.3, "yellow", 2.1, 5), (5.0, "red", 2.0, 10),
                               (5.0, "white", 3.0, 5), (3.3, "blue", 3.0, 1)):
    r = (supply - vf) / (ma / 1000)
    fit = e12_up(r)
    current = (supply - vf) / fit
    print(f"{supply:.1f} V, {colour:6s} LED at {vf:.1f} V, {ma:2d} mA: R = {r:5.0f} ohms, fit {fit:3d}: "
          f"{current * 1000:.2f} mA, {current * current * fit * 1000:.1f} mW in the resistor")
vdd, vol, iol, c = 3.3, 0.4, 0.003, 50e-12  # a pin that sinks 3 mA at 0.4 V, and 50 pF of wiring
print(f"pull-up on {vdd:.1f} V: at least (V_DD - V_OL) / I_OL = {(vdd - vol) / iol:.0f} ohms")
for r in (1000, 2200, 4700, 10000, 47000):
    print(f"  {r:5d} ohms: rise time 2.2 R C = {2.2 * r * c * 1e9:6.0f} ns, {vdd / r * 1000:.3f} mA while held low")
