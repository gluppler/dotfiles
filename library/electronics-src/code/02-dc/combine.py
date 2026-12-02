"""Series and parallel resistors, and voltage and current dividers, with and without a load."""


def series(rs):
    total = 0.0
    for r in rs:
        total += r
    return total


def parallel(rs):
    """In parallel the conductances add."""
    g = 0.0
    for r in rs:
        g += 1 / r
    return 1 / g


def divider(vin, r1, r2):
    """V_out = V_in R2 / (R1 + R2), with nothing drawing current from the output."""
    return vin * r2 / (r1 + r2)


rs = [1000.0, 2200.0, 4700.0]
print(f"1k, 2.2k and 4.7k: {series(rs):.0f} ohm in series, {parallel(rs):.1f} ohm in parallel")
print(f"10k in parallel with 1k: {parallel([10e3, 1e3]):.1f} ohm; two 10k: {parallel([10e3, 10e3]):.1f} ohm")
print(f"5 V on 10k over 4.7k: {divider(5.0, 10e3, 4.7e3):.3f} V")
for load in (0.0, 1e6, 220e3, 100e3):
    # A load sits in parallel with the lower resistor.
    bottom = 100e3 if load == 0 else parallel([100e3, load])
    name = "no load" if load == 0 else f"a {load / 1e3:.0f}k load"
    print(f"4.2 V on 100k over 100k with {name}: {divider(4.2, 100e3, bottom):.3f} V")
i, r1, r2 = 3e-3, 1e3, 2e3
print(f"{i * 1e3:.0f} mA into 1k and 2k in parallel: {i * r2 / (r1 + r2) * 1e3:.3f} mA through 1k, "
      f"{i * r1 / (r1 + r2) * 1e3:.3f} mA through 2k")
