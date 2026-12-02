"""Charge, current and energy in a capacitor, parallel plates, and capacitors combined."""
EPS0 = 8.854187817e-12  # permittivity of free space, farads per metre


def plates(eps_r, area, gap):
    """C = eps0 eps_r A / d."""
    return EPS0 * eps_r * area / gap


def series(a, b):
    """In series capacitors combine like resistors in parallel."""
    return 1 / (1 / a + 1 / b)


c, v = 100e-9, 5.0
print(f"100 nF at {v:.0f} V: q = {c * v * 1e6:.3f} uC, W = {0.5 * c * v * v * 1e6:.3f} uJ")
for name, slew in (("1 V/ms", 1e3), ("1 V/us", 1e6), ("1 V/ns", 1e9)):
    print(f"  changing at {name} takes i = C dv/dt = {c * slew * 1e3:.1f} mA")
print(f"a 1 F supercapacitor at 2.7 V holds {0.5 * 1.0 * 2.7 * 2.7:.3f} J")
for name, eps_r, area, gap in (("1 cm^2 in air, 1 mm apart", 1.0, 1e-4, 1e-3),
                               ("1 cm^2 pad over 1.6 mm FR-4", 4.5, 1e-4, 1.6e-3),
                               ("100 cm^2 of planes 0.1 mm apart", 4.3, 1e-2, 0.1e-3)):
    print(f"{name}: {plates(eps_r, area, gap) * 1e12:.2f} pF")
print(f"10 uF in parallel with 100 nF: {(10e-6 + 100e-9) * 1e6:.2f} uF")
print(f"1 uF in series with 1 uF: {series(1e-6, 1e-6) * 1e6:.2f} uF; "
      f"100 nF in series with 10 nF: {series(100e-9, 10e-9) * 1e9:.2f} nF")
