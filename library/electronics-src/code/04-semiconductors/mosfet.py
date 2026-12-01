"""A MOSFET's drain current in its regions, its loss as a switch, and CMOS switching power."""


def drain_current(k, vth, vgs, vds):
    """The square-law model. Returns the current and a region: 0 off, 1 triode, 2 saturation."""
    vov = vgs - vth  # the overdrive above threshold
    if vov <= 0:
        return 0.0, 0
    if vds < vov:
        return k * (vov * vds - 0.5 * vds * vds), 1
    return 0.5 * k * vov * vov, 2


REGIONS = ("off", "triode", "saturation")
k, vth = 2.0, 1.5  # A/V^2 and V
for vgs in (1.0, 2.5, 3.3):
    for vds in (0.2, 1.0, 3.0):
        i, region = drain_current(k, vth, vgs, vds)
        print(f"v_GS {vgs:.1f} V, v_DS {vds:.1f} V: {i:.3f} A, {REGIONS[region]}")
    if vgs > vth:
        print(f"  near v_DS = 0 it is a resistor of 1 / (k (v_GS - V_th)) = {1 / (k * (vgs - vth)):.3f} ohm")
for amps, r_on in ((2.0, 0.030), (5.0, 0.030), (10.0, 0.025)):
    print(f"{amps:.0f} A through {r_on * 1e3:.0f} mohm: {amps * amps * r_on:.3f} W")
alpha, c = 0.1, 1e-9
for vdd, f in ((3.3, 100e6), (1.8, 100e6), (1.8, 50e6), (1.0, 1e9)):
    print(f"CMOS, alpha {alpha:.1f}, 1 nF switched, {vdd:.1f} V at {f / 1e6:.0f} MHz: "
          f"{alpha * c * vdd * vdd * f * 1e3:.1f} mW")
