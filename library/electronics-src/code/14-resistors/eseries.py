"""E-series values: n values per decade, each about 10^(1/n) times the last, rounded to two
significant figures for E3 to E24 and three for E48 to E192. The rule against the old E24 list,
whether a series with its tolerance covers every value, and the nearest values to some targets."""
import math

E24 = (10, 11, 12, 13, 15, 16, 18, 20, 22, 24, 27, 30, 33, 36, 39, 43, 47, 51, 56, 62, 68, 75, 82, 91)


def rule(n, k):
    """The k-th value of series En by the rule: 10..99 for n <= 24, 100..999 above."""
    scale = 10 if n <= 24 else 100
    return int(math.floor(scale * 10 ** (k / n) + 0.5))


def mantissa(n, k):
    """Value k of En as used (E24 from its list); k = n is the first value of the next decade."""
    if k == n:
        return 100 if n <= 24 else 1000
    return E24[k] if n == 24 else rule(n, k)


def power(e):
    """10 to the integer power e, as a double, by repeated multiplying."""
    p = 1.0
    for _ in range(e):
        p = p * 10
    return p


print("E96 by the rule, 100 to 976:")
for row in range(8):
    print(" ".join(f"{rule(96, 12 * row + j):4d}" for j in range(12)))
print("E24: the rule against the list in use:")
for k in range(24):
    if rule(24, k) != E24[k]:
        print(f"  step {k:2d}: rule {rule(24, k)}, in use {E24[k]}")
print("E12 is every second E24 value:", " ".join(f"{E24[k]}" for k in range(0, 24, 2)))
print("E6 is every fourth:", " ".join(f"{E24[k]}" for k in range(0, 24, 4)),
      "and E3 every eighth:", " ".join(f"{E24[k]}" for k in range(0, 24, 8)))
for n, tol in ((6, 20), (12, 10), (24, 5), (48, 2), (96, 1), (192, 0.5)):
    step = 10 ** (1 / n)
    span = (1 + tol / 100) / (1 - tol / 100)
    if span >= step:
        verdict = "the tolerance bands overlap, every value is covered"
    else:
        verdict = "gaps between the bands"
    print(f"E{n:<3d} at {tol:4.1f}%: step x{step:.4f}, band spans x{span:.4f}: {verdict}")
for target in (4900.0, 1234.0, 7000.0, 62.0):
    d = int(math.floor(math.log10(target)))
    for n, digits in ((24, 2), (96, 3)):
        best, err = 0.0, 1e9
        for k in range(n + 1):
            e = d - (digits - 1)
            value = mantissa(n, k) * power(e) if e >= 0 else mantissa(n, k) / power(-e)
            gap = abs(math.log(target / value))
            if gap < err:
                best, err = value, gap
        if n == 24:
            print(f"wanted {target:.1f} ohm: nearest E24 {best:.1f} ({(best - target) / target * 100:.2f}%)", end="")
        else:
            print(f", nearest E96 {best:.1f} ({(best - target) / target * 100:.2f}%)")
