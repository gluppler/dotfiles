"""Points between frames in two dimensions: rotation, homogeneous transforms, chains of them,
the inverse as a transpose, and why the order of transforms matters."""
import math


def tidy(x):
    """Rounding can leave a remainder such as -1e-16 where the answer is zero; show it as zero."""
    return 0.0 if abs(x) < 1e-9 else x


def transform(degrees, tx, ty):
    """The homogeneous transform of a frame turned by `degrees` and moved by (tx, ty)."""
    a = degrees * math.pi / 180
    c, s = math.cos(a), math.sin(a)
    return [[c, -s, tx], [s, c, ty], [0.0, 0.0, 1.0]]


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


def apply(t, x, y):
    """[x0, y0, 1] = T [x1, y1, 1]"""
    return t[0][0] * x + t[0][1] * y + t[0][2], t[1][0] * x + t[1][1] * y + t[1][2]


def inverse(t):
    """R^-1 = R^T, and the move undone in the turned frame: -R^T t."""
    tx, ty = t[0][2], t[1][2]
    return [[t[0][0], t[1][0], -(t[0][0] * tx + t[1][0] * ty)],
            [t[0][1], t[1][1], -(t[0][1] * tx + t[1][1] * ty)],
            [0.0, 0.0, 1.0]]


def show(name, t):
    print(name)
    for row in t:
        print("  [" + " ".join(f"{tidy(v):8.4f}" for v in row) + "]")


for degrees in (0, 30, 60, 90):
    x, y = apply(transform(degrees, 6, 2), 3, 1)
    print(f"body frame at (6, 2) turned {degrees:2d} degrees: body point (3, 1) is world ({tidy(x):.4f}, {tidy(y):.4f})")
t01 = transform(90, 4, 0)   # frame 1 in the world: turned 90 degrees, at (4, 0)
t12 = transform(-45, 2, 0)  # frame 2 in frame 1: turned -45 degrees, 2 along frame 1's x axis
t02 = multiply(t01, t12)
show("0T2 = 0T1 1T2:", t02)
x, y = apply(t02, 1, 0)
print(f"frame 2's point (1, 0) in the world: ({tidy(x):.4f}, {tidy(y):.4f})")
bx, by = apply(inverse(t02), x, y)
print(f"and back through the inverse: ({tidy(bx):.4f}, {tidy(by):.4f})")
show("T T^-1:", multiply(t02, inverse(t02)))
turn, move = transform(90, 0, 0), transform(0, 2, 0)
x1, y1 = apply(multiply(move, turn), 1, 0)
x2, y2 = apply(multiply(turn, move), 1, 0)
print(f"(1, 0) turned 90 degrees, then moved 2 along x: ({tidy(x1):.4f}, {tidy(y1):.4f})")
print(f"(1, 0) moved 2 along x, then turned 90 degrees: ({tidy(x2):.4f}, {tidy(y2):.4f})")
