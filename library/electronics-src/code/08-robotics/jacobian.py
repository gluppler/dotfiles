"""The Jacobian of a two-link arm: tip velocity from joint speeds, checked by moving the
joints a little; joint torques from a force at the tip; the determinant near a singularity;
and the same arm built from Denavit-Hartenberg transforms."""
import math

L1, L2 = 1.0, 0.8  # link lengths, m


def tidy(x):
    """Rounding can leave a remainder such as -1e-16 where the answer is zero; show it as zero."""
    return 0.0 if abs(x) < 1e-9 else x


def forward(t1, t2):
    return L1 * math.cos(t1) + L2 * math.cos(t1 + t2), L1 * math.sin(t1) + L2 * math.sin(t1 + t2)


def jacobian(t1, t2):
    s1, c1, s12, c12 = math.sin(t1), math.cos(t1), math.sin(t1 + t2), math.cos(t1 + t2)
    return [[-L1 * s1 - L2 * s12, -L2 * s12], [L1 * c1 + L2 * c12, L2 * c12]]


def dh(theta, d, a, alpha):
    """One link's Denavit-Hartenberg transform."""
    ct, st, ca, sa = math.cos(theta), math.sin(theta), math.cos(alpha), math.sin(alpha)
    return [[ct, -st * ca, st * sa, a * ct], [st, ct * ca, -ct * sa, a * st], [0.0, sa, ca, d], [0.0, 0.0, 0.0, 1.0]]


def multiply(a, b):
    out = []
    for i in range(4):
        row = []
        for j in range(4):
            total = 0.0
            for k in range(4):
                total += a[i][k] * b[k][j]
            row.append(total)
        out.append(row)
    return out


t1, t2 = 30 * math.pi / 180, 60 * math.pi / 180
j = jacobian(t1, t2)
print(f"theta1 30, theta2 60 degrees: J = [[{tidy(j[0][0]):.4f}, {tidy(j[0][1]):.4f}], "
      f"[{tidy(j[1][0]):.4f}, {tidy(j[1][1]):.4f}]]")
w1, w2 = 0.5, -0.2  # joint speeds, rad/s
vx, vy = j[0][0] * w1 + j[0][1] * w2, j[1][0] * w1 + j[1][1] * w2
h = 0.0001  # seconds: move the joints this long either way and see where the tip goes
ax, ay = forward(t1 - w1 * h, t2 - w2 * h)
bx, by = forward(t1 + w1 * h, t2 + w2 * h)
print(f"joints at 0.5 and -0.2 rad/s: J w = ({vx:.4f}, {vy:.4f}) m/s; "
      f"moving the joints: ({(bx - ax) / (2 * h):.4f}, {(by - ay) / (2 * h):.4f}) m/s")
fx, fy = 0.0, -10.0  # a load pulling the tip down
print(f"10 N pulling the tip down: J^T F = ({tidy(j[0][0] * fx + j[1][0] * fy):.4f}, "
      f"{tidy(j[0][1] * fx + j[1][1] * fy):.4f}) N m at the joints")
for degrees in (60, 10, 1, 0):
    j = jacobian(t1, degrees * math.pi / 180)
    det = j[0][0] * j[1][1] - j[0][1] * j[1][0]
    formula = L1 * L2 * math.sin(degrees * math.pi / 180)
    if abs(det) < 1e-9:
        print(f"theta2 {degrees:2d}: det J = {tidy(det):.6f}, l1 l2 sin(theta2) = {tidy(formula):.6f}: "
              f"a singularity, the arm straight out")
        continue
    # Joint speeds for the tip to move at 0.1 m/s along x: w = J^-1 v.
    w1, w2 = j[1][1] * 0.1 / det, -j[1][0] * 0.1 / det
    print(f"theta2 {degrees:2d}: det J = {det:.6f}, l1 l2 sin(theta2) = {formula:.6f}; "
          f"0.1 m/s along x takes {tidy(w1):8.4f} and {tidy(w2):8.4f} rad/s")
tip = multiply(dh(t1, 0.0, L1, 0.0), dh(t2, 0.0, L2, 0.0))
x, y = forward(t1, t2)
print(f"A1 A2 times the origin: ({tip[0][3]:.4f}, {tip[1][3]:.4f}, {tidy(tip[2][3]):.4f}); "
      f"forward kinematics: ({x:.4f}, {y:.4f})")
