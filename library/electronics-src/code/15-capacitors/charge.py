"""What a capacitor holds. Plates of area A a distance d apart, with a dielectric of relative
permittivity er between them, make C = eps0 er A / d. The charge is Q = C V and the energy C V^2 / 2,
and a current I = C dV/dt flows only while the voltage changes. In parallel capacitances add; in
series their reciprocals add, and the smallest takes the largest share of the voltage."""

eps0 = 8.854e-12  # F/m
print("parallel plates:")
for name, er, area, gap in (("1 cm2 in air, 1 mm apart", 1.0, 1.0, 1.0),
                            ("1 cm2 of polypropylene film, 10 um thick", 2.2, 1.0, 0.01),
                            ("10 x 10 cm of board planes, 0.1 mm of FR-4", 4.3, 100.0, 0.1)):
    c = eps0 * er * area * 1e-4 / (gap * 1e-3)  # area in cm^2, gap in mm
    print(f"  {name}: {c * 1e12:.2f} pF")
print("charge and energy:")
for name, c, v in (("100 uF", 100e-6, 12.0), ("10 uF", 10e-6, 400.0), ("4700 uF", 4700e-6, 50.0), ("1 F", 1.0, 2.7)):
    print(f"  {name:7s} at {v:5.1f} V: Q {c * v * 1e3:8.1f} mC, E {c * v * v / 2:7.4f} J")
print(f"1 nF swung through 3.3 V in 2 ns draws {1e-9 * 3.3 / 2e-9:.2f} A while it swings")
print(f"1 mA into 1 uF ramps it at {1e-3 / 1e-6 / 1000:.1f} V/ms")
a, b = 10e-6, 22e-6
print(f"10 uF and 22 uF: {(a + b) * 1e6:.3f} uF in parallel, {a * b / (a + b) * 1e6:.3f} uF in series")
total = 12.0
print(f"in series across {total:.0f} V the 10 uF takes {total * b / (a + b):.3f} V and the 22 uF {total * a / (a + b):.3f} V")
