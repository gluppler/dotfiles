"""A two-link arm: forward kinematics, inverse kinematics with both elbow solutions,
and each solution run forwards again to check it reaches the target."""
import math

L1, L2 = 1.0, 0.8  # link lengths, m


def forward(t1, t2):
    return L1 * math.cos(t1) + L2 * math.cos(t1 + t2), L1 * math.sin(t1) + L2 * math.sin(t1 + t2)


def solve(x, y, elbow):
    """Joint angles in radians that put the tip at (x, y); None if out of reach.
    elbow +1 bends the elbow below the line from base to tip, -1 above it."""
    c = (x * x + y * y - L1 * L1 - L2 * L2) / (2 * L1 * L2)
    if abs(c) > 1:
        return None
    t2 = math.atan2(elbow * math.sqrt(1 - c * c), c)
    t1 = math.atan2(y, x) - math.atan2(L2 * math.sin(t2), L1 + L2 * math.cos(t2))
    return t1, t2


x, y = forward(35 * math.pi / 180, 70 * math.pi / 180)
print(f"forward: theta1 35, theta2 70 degrees put the tip at ({x:.4f}, {y:.4f})")
for x, y in ((x, y), (1.2, 0.6), (0.3, -0.4), (2.0, 0.5)):
    for elbow in (1, -1):
        angles = solve(x, y, elbow)
        if angles is None:
            print(f"({x:.4f}, {y:.4f}): out of reach, {math.sqrt(x * x + y * y):.4f} m away against "
                  f"l1 + l2 = {L1 + L2:.1f} m")
            break
        t1, t2 = angles
        fx, fy = forward(t1, t2)
        print(f"({x:.4f}, {y:.4f}) elbow {'down' if elbow > 0 else 'up  '}: theta1 {t1 * 180 / math.pi:9.4f}, "
              f"theta2 {t2 * 180 / math.pi:9.4f} degrees; forwards again: ({fx:.4f}, {fy:.4f})")
