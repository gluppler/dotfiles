"""Inverting, non-inverting, summing and difference amplifiers, with ideal op-amps."""


def tidy(x):
    """Rounding can leave a remainder such as -2e-15 where the answer is zero; show it as zero."""
    return 0.0 if abs(x) < 1e-9 else x


def inverting(v, rf, rin):
    return -rf / rin * v


def noninverting(v, rf, rg):
    return (1 + rf / rg) * v


def difference(v1, v2, r1, r2):
    return r2 / r1 * (v2 - v1)


print(f"inverting, 100k over 10k: gain {inverting(1.0, 100e3, 10e3):.1f}, 0.25 V in gives "
      f"{inverting(0.25, 100e3, 10e3):.2f} V, input impedance 10k")
print(f"non-inverting, 90k over 10k: gain {noninverting(1.0, 90e3, 10e3):.1f}; "
      f"the follower: gain {noninverting(1.0, 0.0, 10e3):.1f}")
# A 4-bit DAC: bit 3 through R, bit 2 through 2R, bit 1 through 4R, bit 0 through 8R, summed into R_f.
r, rf, high = 10e3, 5e3, 3.3
for code in (0, 1, 2, 3, 8, 15):
    total = 0.0
    for bit in range(4):
        if (code >> bit) & 1:
            total += high / (r * (1 << (3 - bit)))
    print(f"DAC code {code:2d} ({code:04b}): {tidy(-rf * total):7.4f} V")
for amps in (0.5, 1.0, 2.0):
    v2 = amps * 0.1  # across a 0.1 ohm shunt to ground
    print(f"{amps:.1f} A through 0.1 ohm, gain 100k / 10k: {difference(0.0, v2, 10e3, 100e3):.3f} V")
print(f"the same shunt on a 12 V rail, inputs 12.000 and 12.100 V: {difference(12.0, 12.1, 10e3, 100e3):.3f} V")
