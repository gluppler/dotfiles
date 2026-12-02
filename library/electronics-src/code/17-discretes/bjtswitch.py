"""Bipolar transistors as switches. To saturate, a transistor needs a base current well above IC / hFE:
a forced gain IC / IB of 10 to 20 for an ordinary transistor, about 250 for a Darlington. A Darlington's
gain is about the product of its two transistors' gains, b1 b2 + b1 + b2, but it cannot saturate below
one VBE plus the first transistor's saturation voltage, so it runs hotter."""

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


vgpio, vbe = 3.3, 0.75
coil = 12.0 / 400.0
ib = coil / 10
rb = below((vgpio - vbe) / ib)
print(f"relay coil, 12 V and 400 ohm: {coil * 1000:.0f} mA; a forced gain of 10 wants {ib * 1000:.1f} mA of base current")
print(f"  base resistor from 3.3 V: at most {(vgpio - vbe) / ib:.0f} ohm, use {rb:.0f}: {(vgpio - vbe) / rb * 1000:.2f} mA")
amps = 2.0
print("a 2 A solenoid:")
for name, gain, vsat in (("single transistor", 10.0, 0.5), ("Darlington       ", 250.0, 1.1)):
    print(f"  {name}: base current {amps / gain * 1000:5.1f} mA, saturation {vsat:.1f} V, {vsat * amps:.1f} W")
print(f"  25 mOhm MOSFET   : no gate current once switched, {amps * amps * 0.025:.2f} W")
b1, b2 = 50.0, 30.0
print(f"a Darlington of gains {b1:.0f} and {b2:.0f}: {b1 * b2 + b1 + b2:.0f} in all")
