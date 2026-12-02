"""Dies per wafer, yield and cost. A round wafer of diameter d holds about N = pi (d/2)^2 / A - pi d / sqrt(2 A)
dies of area A; the second term counts the partial dies lost round the edge. Random defects, D0 per unit area,
spoil dies. With defects that cluster, the yield is Y = (1 + D0 A / alpha)^-alpha with alpha about 2; the
Poisson model, which assumes no clustering, gives the lower Y = exp(-D0 A). Each good die costs the wafer's
price over N Y, so the cost of a die grows faster than its area. Moore's law: the transistors on a chip
doubled about every two years, N(t) = N0 2^((t - t0) / 2)."""
import math

d, wafer, d0 = 300.0, 17000.0, 0.001
print("300 mm wafer costing 17000 dollars, 0.1 defects per square cm:")
print("    area   dies   yield  Poisson   good dies   dollars per good die")
cost = {}
for area in (25.0, 100.0, 200.0, 400.0, 800.0):
    dies = int(math.pi * math.pow(d / 2, 2) / area - math.pi * d / math.sqrt(2 * area))
    y = (1 + d0 * area / 2) ** -2
    poisson = math.exp(-d0 * area)
    good = dies * y
    cost[area] = wafer / good
    print(f"  {area:4.0f} mm2 {dies:5d} {y * 100:6.1f} % {poisson * 100:6.1f} % {good:10.1f} {wafer / good:10.2f}")
mono = (cost[800.0] + 120) / 0.99
chiplets = (4 * cost[200.0] + 260) / 0.97
print(f"one 800 mm2 die in a $120 package, 99 % assembly yield: {mono:.2f} dollars")
print(f"four tested 200 mm2 chiplets in a $260 package, 97 % assembly yield: {chiplets:.2f} dollars")
print("Moore's law, doubling every two years from 2300 transistors in 1971:")
for year in (1971, 1981, 1991, 2001, 2011, 2021):
    print(f"  {year}: {2300 * 2 ** ((year - 1971) / 2):.0f}")
