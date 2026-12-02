"""A Zener diode as a shunt regulator, and a TVS diode as a clamp. The series resistor must pass the
largest load current plus a little for the Zener at the lowest input: R <= (Vin,min - VZ) / (IL + IZ).
With no load at the highest input all of it goes through the Zener. Its dynamic resistance rz sets how
well it regulates. A TVS diode clamps at about VBR + Rd I, where Rd comes from the datasheet's
breakdown and clamping voltages; a surge from a source resistance Rs drives I = (V - VBR) / (Rs + Rd)."""

E24 = (1.0, 1.1, 1.2, 1.3, 1.5, 1.6, 1.8, 2.0, 2.2, 2.4, 2.7, 3.0, 3.3, 3.6, 3.9, 4.3, 4.7, 5.1, 5.6, 6.2,
       6.8, 7.5, 8.2, 9.1)


def below(x):
    """The largest E24 value not above x."""
    d = 1.0
    while d * 10 <= x:
        d *= 10
    best = 0.0
    for v in E24:
        if v * d <= x:
            best = v * d
    return best


vmin, vmax, vz, iload, izmin, rz = 9.0, 15.0, 5.6, 0.020, 0.005, 10.0
rmax = (vmin - vz) / (iload + izmin)
r = below(rmax)
print(f"5.6 V from 9 to 15 V, up to 20 mA: R at most {rmax:.1f} ohm, use {r:.0f} ohm")
print(f"no load at 15 V: Zener {vz * (vmax - vz) / r:.3f} W, resistor {(vmax - vz) ** 2 / r:.3f} W")
print(f"line regulation, 9 to 15 V with no load: {(vmax - vmin) * rz / (r + rz) * 1000:.0f} mV")
print(f"load regulation, 0 to 20 mA: {iload * rz * r / (r + rz) * 1000:.0f} mV")
vwm, vbr, vc, ipp = 28.0, 31.1, 45.4, 13.2  # a 600 W TVS for a 24 V line, rated for 10/1000 us pulses
rd = (vc - vbr) / ipp
print(f"TVS for a 24 V line: stand-off {vwm:.0f} V, breakdown {vbr:.1f} V, {vc:.1f} V at {ipp:.1f} A: Rd {rd:.3f} ohm")
for surge, rs in ((500.0, 42.0), (1000.0, 42.0), (500.0, 2.0)):
    i = (surge - vbr) / (rs + rd)
    print(f"  {surge:4.0f} V through {rs:2.0f} ohm: {i:6.1f} A, clamped at {vbr + rd * i:6.1f} V, "
          f"{(vbr + rd * i) * i:7.0f} W peak")
