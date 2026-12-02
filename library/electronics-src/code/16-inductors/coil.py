"""An air-core coil. Wheeler's formula gives the inductance of a single-layer coil of radius r and
length l, both in centimetres, wound with N turns: L = 0.394 r^2 N^2 / (9 r + 10 l) microhenries,
good to about 1 % when l > 0.8 r. Inductance grows as N^2. The energy held is L I^2 / 2, and a
current can change only as fast as V / L allows, so breaking a current makes a voltage L dI/dt."""


def wheeler(r, length, turns):
    return 0.394 * r * r * turns * turns / (9 * r + 10 * length)


print("single-layer air coils:")
for r, length, turns in ((0.5, 1.0, 10), (0.5, 1.0, 20), (0.5, 2.0, 20), (1.0, 2.0, 20), (2.5, 5.0, 40)):
    print(f"  r {r:.1f} cm, length {length:.1f} cm, {turns:2d} turns: {wheeler(r, length, turns):7.3f} uH")
print(f"doubling the turns on the same former: x{wheeler(0.5, 1.0, 20) / wheeler(0.5, 1.0, 10):.2f}")
for name, ell, amps in (("relay coil, 0.5 H", 0.5, 0.1), ("buck inductor, 10 uH", 10e-6, 3.0),
                        ("choke, 10 mH", 10e-3, 1.0)):
    print(f"{name} at {amps:.1f} A holds {ell * amps * amps / 2 * 1000:8.3f} mJ")
ell, amps, fall = 0.5, 0.1, 1e-6
print(f"breaking 100 mA in a 0.5 H coil within 1 us would need {ell * amps / fall:.0f} V; "
      f"a diode across it lets the current fall over {ell / 60.0 * 1000:.1f} ms through 60 ohms of winding")
volts, ell = 12.0, 10e-6
print(f"12 V across 10 uH ramps the current at {volts / ell / 1e6:.1f} A/us: 3 A in {3.0 * ell / volts * 1e6:.2f} us")
