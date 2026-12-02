"""What an equation looks like in three dimensions, where its meaning is a shape in space.

Only equations about directions, angles and paths get a view: phasors and e^{jθ} as helices,
impedance moving through the complex plane, rotations and frames, a robot arm, a path in
position and heading, a counter on a wheel, a truth table on the cube of its inputs. Each is
drawn with lines, arrows and a few solids that the reader turns. Equations that relate a value
to two others stay as 2D graphs: as folded surfaces they read worse, not better. Each entry
returns a solid.Model and a caption saying what to look for; page.eq() shows it under the
equation.
"""
import math

import page
from solid import Model


def curve(title, points, labels, note, walls=True, frames=None):
    """A curve in space, (x, y, z) already in model units, with its shadows on the floor and back wall
    (walls=True), on the floor only (walls='floor') or none (walls=False)."""
    m = Model(title, 900, 420, azimuth=-35, elevation=22)
    sets = frames or [(None, points)]
    for name, pts in sets:
        if name:
            m.frame(name)
        m.line(pts, 'w curve')
        if walls:
            # The floor below the curve and the wall behind it (larger y is further from the viewer).
            far_y = max(p[1] for p in pts) + 0.6
            lo_z = min(p[2] for p in pts) - 0.6
            m.line([(p[0], p[1], lo_z) for p in pts], 'w thin dash')
            if walls != 'floor':
                m.line([(p[0], far_y, p[2]) for p in pts], 'w thin dots')
    m.shared()
    for (a, b, words) in labels:
        m.arrow(a, b)
        m.label(b, words, 0, -10, cls='t')
    return m, note


def triad(m, R, origin=(0, 0, 0), length=1.0, names=('x', 'y', 'z'), cls='w'):
    """A coordinate frame: the columns of rotation matrix R drawn as arrows from origin."""
    for k, name in enumerate(names):
        tip = tuple(origin[i] + length * R[i][k] for i in range(3))
        m.arrow(origin, tip, cls)
        if name:
            m.label(tip, name, 0, -8, cls='t')


def rot(axis, angle):
    c, s = math.cos(angle), math.sin(angle)
    if axis == 'x':
        return [[1, 0, 0], [0, c, -s], [0, s, c]]
    if axis == 'y':
        return [[c, 0, s], [0, 1, 0], [-s, 0, c]]
    return [[c, -s, 0], [s, c, 0], [0, 0, 1]]


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def register(key):
    def wrap(fn):
        page.IN3D[key] = fn
        return fn
    return wrap
