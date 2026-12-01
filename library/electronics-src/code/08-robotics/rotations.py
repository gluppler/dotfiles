"""Rotations in three dimensions: roll, pitch and yaw as matrices, the angles read back,
gimbal lock, and quaternions: rotating a vector, chaining rotations, and slerp."""
import math


def tidy(x):
    """Rounding can leave a remainder such as -1e-16 where the answer is zero; show it as zero."""
    return 0.0 if abs(x) < 1e-9 else x


def axis_matrix(axis, degrees):
    """The basic rotation about axis 0 (x), 1 (y) or 2 (z)."""
    a = degrees * math.pi / 180
    c, s = math.cos(a), math.sin(a)
    if axis == 0:
        return [[1.0, 0.0, 0.0], [0.0, c, -s], [0.0, s, c]]
    if axis == 1:
        return [[c, 0.0, s], [0.0, 1.0, 0.0], [-s, 0.0, c]]
    return [[c, -s, 0.0], [s, c, 0.0], [0.0, 0.0, 1.0]]


def multiply(a, b):
    out = []
    for i in range(3):
        row = []
        for j in range(3):
            total = 0.0
            for k in range(3):
                total += a[i][k] * b[k][j]
            row.append(total)
        out.append(row)
    return out


def attitude(roll, pitch, yaw):
    """R = Rz(yaw) Ry(pitch) Rx(roll), in degrees."""
    return multiply(axis_matrix(2, yaw), multiply(axis_matrix(1, pitch), axis_matrix(0, roll)))


def difference(a, b):
    """The largest difference between two matrices' entries."""
    most = 0.0
    for i in range(3):
        for j in range(3):
            most = max(most, abs(a[i][j] - b[i][j]))
    return most


def quaternion(axis, degrees):
    """q = (cos(theta/2), u sin(theta/2)) for a unit axis u."""
    half = degrees * math.pi / 180 / 2
    s = math.sin(half)
    return (math.cos(half), axis[0] * s, axis[1] * s, axis[2] * s)


def qmul(a, b):
    """(w1 w2 - v1 . v2, w1 v2 + w2 v1 + v1 x v2)"""
    w1, x1, y1, z1 = a
    w2, x2, y2, z2 = b
    return (w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2,
            w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2,
            w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2,
            w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2)


def rotate(q, v):
    """v' = q v q*, with v written as the quaternion (0, v)."""
    _, x, y, z = qmul(qmul(q, (0.0, v[0], v[1], v[2])), (q[0], -q[1], -q[2], -q[3]))
    return x, y, z


def slerp(a, b, t):
    """Along the sphere of unit quaternions, from a at t = 0 to b at t = 1."""
    angle = math.acos(a[0] * b[0] + a[1] * b[1] + a[2] * b[2] + a[3] * b[3])
    wa, wb = math.sin((1 - t) * angle) / math.sin(angle), math.sin(t * angle) / math.sin(angle)
    return (wa * a[0] + wb * b[0], wa * a[1] + wb * b[1], wa * a[2] + wb * b[2], wa * a[3] + wb * b[3])


r = attitude(10, 20, 30)
print("R = Rz(30) Ry(20) Rx(10):")
for row in r:
    print("  [" + " ".join(f"{tidy(v):8.4f}" for v in row) + "]")
roll = math.atan2(r[2][1], r[2][2]) * 180 / math.pi
pitch = math.atan2(-r[2][0], math.sqrt(r[0][0] * r[0][0] + r[1][0] * r[1][0])) * 180 / math.pi
yaw = math.atan2(r[1][0], r[0][0]) * 180 / math.pi
print(f"angles read back from R: roll {roll:.4f}, pitch {pitch:.4f}, yaw {yaw:.4f}")
for pitch in (80, 89, 90):
    gap = difference(attitude(30, pitch, 10), attitude(50, pitch, 30))
    print(f"pitch {pitch}: roll 30, yaw 10 and roll 50, yaw 30 differ by up to {gap:.4f}")
print("at pitch 90 only roll - yaw matters: a degree of freedom is lost, which is gimbal lock")
qz = quaternion((0.0, 0.0, 1.0), 90)
x, y, z = rotate(qz, (1.0, 0.0, 0.0))
print(f"q for 90 degrees about z: ({qz[0]:.4f}, {qz[1]:.4f}, {qz[2]:.4f}, {qz[3]:.4f}); "
      f"q v q* turns (1, 0, 0) to ({tidy(x):.4f}, {tidy(y):.4f}, {tidy(z):.4f})")
qx = quaternion((1.0, 0.0, 0.0), 90)
both = qmul(qx, qz)  # first about z, then about x: the later rotation goes on the left
x, y, z = rotate(both, (1.0, 0.0, 0.0))
m = multiply(axis_matrix(0, 90), axis_matrix(2, 90))
print(f"90 about z, then 90 about x: qx qz gives ({tidy(x):.4f}, {tidy(y):.4f}, {tidy(z):.4f}), "
      f"Rx Rz gives ({tidy(m[0][0]):.4f}, {tidy(m[1][0]):.4f}, {tidy(m[2][0]):.4f})")
length = math.sqrt(both[0] * both[0] + both[1] * both[1] + both[2] * both[2] + both[3] * both[3])
print(f"qx qz = ({both[0]:.4f}, {both[1]:.4f}, {both[2]:.4f}, {both[3]:.4f}), length {length:.6f}")
for t in (0.0, 0.25, 0.5, 0.75, 1.0):
    q = slerp((1.0, 0.0, 0.0, 0.0), qz, t)
    print(f"slerp to qz, t = {t:.2f}: ({q[0]:.4f}, {tidy(q[1]):.4f}, {tidy(q[2]):.4f}, {q[3]:.4f}), "
          f"{2 * math.acos(q[0]) * 180 / math.pi:7.4f} degrees about z")
