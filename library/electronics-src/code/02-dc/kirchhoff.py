"""Kirchhoff's laws checked: the currents at a node, and the voltages round a loop."""


def tidy(x):
    """Rounding can leave a remainder such as -4e-16 where the answer is zero; show it as zero."""
    return 0.0 if abs(x) < 1e-9 else x


# Currents into one node, in milliamperes: positive flows in, negative flows out.
node = [3.0, -1.0, -2.0]
total = 0.0
for i in node:
    total += i
print(f"node: {node[0]:.1f} mA in, {-node[1]:.1f} mA and {-node[2]:.1f} mA out, signed sum {tidy(total):.3f} mA")

# A 9 V battery driving 1k, 2k and 3k in series: one loop, one current.
battery, resistors = 9.0, [1000.0, 2000.0, 3000.0]
total_r = 0.0
for r in resistors:
    total_r += r
current = battery / total_r
print(f"loop: {current * 1e3:.3f} mA through {total_r / 1000:.0f}k")
potential = battery
print(f"  the battery lifts the walk to {potential:.3f} V")
for k, r in enumerate(resistors):
    drop = current * r
    potential -= drop
    print(f"  R{k + 1}, {r / 1000:.0f}k, drops {drop:.3f} V, leaving {tidy(potential):.3f} V")
print(f"  back at the start at {tidy(potential):.3f} V: the rises and drops sum to zero")
