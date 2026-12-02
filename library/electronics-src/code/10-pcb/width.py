"""Track width for a current by IPC-2221, I = k dT^0.44 A^0.725: the equation turned round for
the cross-section, divided by the copper thickness; then the current each common width carries."""


def width(current, rise, k, ounces):
    """mm of track for `current` amps at a rise of `rise` degrees."""
    area = (current / (k * rise ** 0.44)) ** (1 / 0.725)  # square mils
    return area / (1.378 * ounces) * 0.0254  # 1 oz copper is 1.378 mil thick


def carries(mm, rise, k, ounces):
    area = mm / 0.0254 * 1.378 * ounces
    return k * rise ** 0.44 * area ** 0.725


print("current  outer 10 C  outer 20 C  inner 10 C  outer 10 C, 2 oz")
for current in (0.25, 0.5, 1.0, 2.0, 3.0, 5.0):
    print(f"{current:5.2f} A  {width(current, 10, 0.048, 1):7.2f} mm  {width(current, 20, 0.048, 1):7.2f} mm  "
          f"{width(current, 10, 0.024, 1):7.2f} mm  {width(current, 10, 0.048, 2):9.2f} mm")
for mm in (0.15, 0.25, 0.5, 1.0, 2.0):
    print(f"a {mm:.2f} mm outer track carries {carries(mm, 10, 0.048, 1):.2f} A for 10 C, "
          f"{carries(mm, 20, 0.048, 1):.2f} A for 20 C")
print(f"doubling the width multiplies the current by 2^0.725 = {2 ** 0.725:.3f}, not 2: a wide track cools "
      f"less well for its size")
