"""Differential drive: wheel speeds to speed, turn rate and turning radius; then odometry
from encoder counts against the exact path, and the drift from a track width 2% wrong."""
import math

TRACK = 0.15                         # m between the wheels
PER_COUNT = math.pi * 0.065 / 360    # m per encoder count: a 65 mm wheel, 360 counts a turn


def odometry(track):
    """Ten counts a period on each wheel for 50 periods, then 8 left and 12 right for 100."""
    x = y = theta = 0.0
    for left, right, periods in ((10, 10, 50), (8, 12, 100)):
        for _ in range(periods):
            dl, dr = left * PER_COUNT, right * PER_COUNT
            ds, dtheta = (dr + dl) / 2, (dr - dl) / track
            x += ds * math.cos(theta + dtheta / 2)  # along the average heading
            y += ds * math.sin(theta + dtheta / 2)
            theta += dtheta
    return x, y, theta


for vl, vr in ((0.2, 0.2), (0.1, 0.2), (0.15, 0.25), (-0.1, 0.1)):
    v, w = (vr + vl) / 2, (vr - vl) / TRACK
    words = f"v_l {vl:5.2f}, v_r {vr:5.2f} m/s: v = {v:.3f} m/s, omega = {w:.3f} rad/s"
    if vr == vl:
        print(words + ", straight on")
    else:
        print(words + f", R = {TRACK / 2 * (vr + vl) / (vr - vl):.3f} m")
x, y, theta = odometry(TRACK)
print(f"odometry:  x {x:.4f} m, y {y:.4f} m, heading {theta * 180 / math.pi:.3f} degrees")
# The exact path: 500 counts straight, then an arc of radius R through 400 counts' difference.
start = 500 * PER_COUNT
radius = TRACK / 2 * (12 + 8) / (12 - 8)
turned = 100 * (12 - 8) * PER_COUNT / TRACK
ex, ey = start + radius * math.sin(turned), radius * (1 - math.cos(turned))
print(f"exact arc: x {ex:.4f} m, y {ey:.4f} m, heading {turned * 180 / math.pi:.3f} degrees")
print(f"odometry is off by {1000 * math.sqrt((x - ex) * (x - ex) + (y - ey) * (y - ey)):.4f} mm")
wx, wy, wtheta = odometry(TRACK * 1.02)
print(f"with the track width taken 2% too wide: heading {wtheta * 180 / math.pi:.3f} degrees, off by "
      f"{1000 * math.sqrt((wx - ex) * (wx - ex) + (wy - ey) * (wy - ey)):.1f} mm")
