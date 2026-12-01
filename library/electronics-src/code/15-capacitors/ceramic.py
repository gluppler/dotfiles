"""Class 2 ceramic capacitors. The EIA code gives the temperature range and how far the value may
move across it: X7R is -55 to 125 C within 15 %. They also age, losing a fixed share per decade of
hours since they were last heated past their Curie point, C(t) = C(1 h) (1 - k log10 t); and they
lose value under DC bias, read here from a curve like the ones datasheets print."""
import math

LOW = (("X", -55), ("Y", -30), ("Z", 10))
HIGH = (("4", 65), ("5", 85), ("6", 105), ("7", 125), ("8", 150), ("9", 200))
CHANGE = (("P", "+/-10%"), ("R", "+/-15%"), ("S", "+/-22%"), ("T", "+22/-33%"), ("U", "+22/-56%"), ("V", "+22/-82%"))
for code in ("X7R", "X5R", "X6S", "X8R", "Y5V", "Z5U"):
    low, high, change = dict(LOW)[code[0]], dict(HIGH)[code[1]], dict(CHANGE)[code[2]]
    print(f"{code}: {low} C to {high} C, the value within {change} of its 25 C value")
for code, k in (("X7R", 1.5), ("X5R", 2.5), ("Y5V", 6.0)):
    print(f"{code} ageing {k:.1f}% a decade: " + ", ".join(
        f"{label} {-k * math.log10(hours):.1f}%" for label, hours in (("1000 h", 1000.0), ("10 years", 87660.0))))
CURVE = ((0.0, 100.0), (1.0, 92.0), (2.0, 78.0), (3.0, 62.0), (4.0, 49.0), (5.0, 39.0), (6.3, 30.0))


def bias(v):
    """Percent of the 0 V value left at v volts, between the points of the curve."""
    for (v1, c1), (v2, c2) in zip(CURVE, CURVE[1:]):
        if v <= v2:
            return c1 + (c2 - c1) * (v - v1) / (v2 - v1)
    return CURVE[-1][1]


print("a 10 uF 6.3 V X5R 0603 under DC bias:")
for volts in (1.8, 3.3, 5.0):
    print(f"  at {volts:.1f} V: {bias(volts):.1f}% left, {10 * bias(volts) / 100:.2f} uF")
worst = 10 * 0.9 * bias(3.3) / 100 * (1 - 2.5 * 3 / 100) * 0.85
print(f"at 3.3 V after 1000 h, at 85 C, and 10% low from the factory: {worst:.2f} uF of the 10 marked")
