"""3D views of equations in the robotics chapter."""
import math

from in3d import Model, curve, matmul, register, rot, triad

I3 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]


def apply(R, p, t=(0, 0, 0)):
    return tuple(sum(R[i][k] * p[k] for k in range(3)) + t[i] for i in range(3))


def craft(m, R, t=(0, 0, 0), scale=1.0):
    """A small aircraft-like body (a box fuselage and a wing) turned by R: something to see roll, pitch and yaw on."""
    s = scale
    for (x0, y0, z0, x1, y1, z1) in ((-1.0, -0.15, -0.12, 1.2, 0.15, 0.12), (-0.2, -1.1, -0.03, 0.4, 1.1, 0.03),
                                     (-1.0, -0.4, -0.02, -0.7, 0.4, 0.02), (-1.0, -0.02, 0.0, -0.7, 0.02, 0.45)):
        corners = [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
        p = {c: apply(R, tuple(v * s for v in c), t) for c in corners}
        faces = [((x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)),
                 ((x0, y0, z0), (x0, y1, z0), (x1, y1, z0), (x1, y0, z0)),
                 ((x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)),
                 ((x0, y1, z0), (x0, y1, z1), (x1, y1, z1), (x1, y1, z0)),
                 ((x0, y0, z0), (x0, y0, z1), (x0, y1, z1), (x0, y1, z0)),
                 ((x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1))]
        for face in faces:
            m.face([p[c] for c in face], 'metal')


def ground_grid(m, half=2.0, z=-1.4):
    for k in range(5):
        v = -half + k * half / 2
        m.line([(v, -half, z), (v, half, z)], 'w faint')
        m.line([(-half, v, z), (half, v, z)], 'w faint')


# 08 Robotics.
@register('Rotation matrix')
def rotation2d():
    m = Model('A 2D rotation, seen in 3D', 900, 420, azimuth=-30, elevation=40)
    circle = [(1.5 * math.cos(2 * math.pi * k / 72), 1.5 * math.sin(2 * math.pi * k / 72), 0) for k in range(73)]
    m.line(circle, 'w faint')
    triad(m, I3, length=1.6, names=('x₀', 'y₀', 'z'), cls='w thin')
    for degrees in (0, 30, 60, 90, 135):
        m.frame(f'θ = {degrees}°')
        R = rot('z', math.radians(degrees))
        triad(m, R, length=1.2, names=('x₁', 'y₁', ''), cls='w')
        p = apply(R, (1.5, 0, 0))
        m.point(p, 5)
        m.label(p, 'p', 10, -6, 'start')
    return m, ('R(θ) turns the frame and every point with it, about the axis out of the plane: the point p stays on '
               'its circle. Columns of R are the new axes written in the old frame.')


@register('Homogeneous transform')
def homogeneous():
    m = Model('Homogeneous coordinates: the plane at height 1', 900, 440, azimuth=-40, elevation=24)
    # The plane w = 1, drawn as a grid so that nothing on it is hidden.
    for k in range(5):
        v = -1 + k
        m.line([(v, -1, 1), (v, 3, 1)], 'w faint')
        m.line([(-1, v, 1), (3, v, 1)], 'w faint')
    m.label((3, 3, 1), 'w = 1', 0, -10)
    square = [(0, 0), (1, 0), (1, 1), (0, 1), (0, 0)]
    m.line([(x, y, 1) for x, y in square], 'w')
    m.label((0.5, 0.5, 1), 'before', 0, -10)
    for frame, (theta, tx, ty) in (('rotate 30°', (30, 0, 0)), ('translate (1.2, 0.8)', (0, 1.2, 0.8)),
                                   ('both', (30, 1.2, 0.8))):
        m.frame(frame)
        c, s = math.cos(math.radians(theta)), math.sin(math.radians(theta))
        moved = [(c * x - s * y + tx, s * x + c * y + ty, 1) for x, y in square]
        m.line(moved, 'w curve')
        for p in moved[:4]:
            m.line([(0, 0, 0), (p[0] * 1.15, p[1] * 1.15, 1.15)], 'w faint')
        m.label(moved[2], 'after', 0, -10)
    m.shared()
    triad(m, I3, length=0.8, names=('x', 'y', 'w'), cls='w thin')
    return m, ('A 2D point (x, y) becomes (x, y, 1): the floor plan lifted to the plane w = 1. In 3D, sliding that '
               'plane sideways is a shear, which is linear, so rotation and translation can share one matrix. The '
               'faint lines from the origin show each corner as a ray through the plane.')


@register('Chained transforms')
def chained():
    m = Model('Chained frames', 900, 420, azimuth=-35, elevation=30)
    R1, t1 = rot('z', math.radians(35)), (2.0, 0.3, 0)
    R2l, t2l = rot('z', math.radians(50)), (1.5, 0, 0)
    R2, t2 = matmul(R1, R2l), apply(R1, t2l, t1)
    triad(m, I3, names=('x₀', 'y₀', 'z₀'), cls='w thin')
    triad(m, R1, t1, 0.8, ('x₁', 'y₁', 'z₁'))
    triad(m, R2, t2, 0.8, ('x₂', 'y₂', 'z₂'))
    m.line([(0, 0, 0), t1, t2], 'w dash')
    m.point(t2, 4)
    return m, ('Frame 2 is placed relative to frame 1, and frame 1 relative to frame 0, so ⁰T₂ = ⁰T₁ ¹T₂: multiply '
               'along the chain, as the dashed path does, to find frame 2 in the base frame.')


@register('Rotations about the axes')
def axes_rotations():
    m = Model('Rotations about each axis', 900, 420, azimuth=-35, elevation=22)
    ground_grid(m)
    for label, R in (('R_x(30°): roll', rot('x', math.radians(30))), ('R_y(30°): pitch', rot('y', math.radians(30))),
                     ('R_z(30°): yaw', rot('z', math.radians(30)))):
        m.frame(label)
        craft(m, R)
        triad(m, R, length=1.6, names=('x', 'y', 'z'), cls='w thin')
    return m, ('The same 30° turn about x (roll), y (pitch) and z (yaw), each leaving its own axis fixed.')


@register('Roll, pitch and yaw')
def rpy():
    m = Model('Roll, then pitch, then yaw', 900, 420, azimuth=-35, elevation=22)
    ground_grid(m)
    roll, pitch, yaw = math.radians(25), math.radians(-20), math.radians(40)
    steps = (('level', I3), ('roll 25°', rot('x', roll)), ('then pitch −20°', matmul(rot('y', pitch), rot('x', roll))),
             ('then yaw 40°', matmul(rot('z', yaw), matmul(rot('y', pitch), rot('x', roll)))))
    for label, R in steps:
        m.frame(label)
        craft(m, R)
        triad(m, R, length=1.6, names=('x', 'y', 'z'), cls='w thin')
    return m, ('R = R_z(ψ) R_y(θ) R_x(φ) applied step by step to a body. The order matters: try the same angles in a '
               'different order and the body ends up facing somewhere else.')


def axis_angle(u, theta):
    ux, uy, uz = u
    c, s = math.cos(theta), math.sin(theta)
    return [[c + ux * ux * (1 - c), ux * uy * (1 - c) - uz * s, ux * uz * (1 - c) + uy * s],
            [uy * ux * (1 - c) + uz * s, c + uy * uy * (1 - c), uy * uz * (1 - c) - ux * s],
            [uz * ux * (1 - c) - uy * s, uz * uy * (1 - c) + ux * s, c + uz * uz * (1 - c)]]


@register('Quaternion rotation')
def quaternion():
    m = Model('Rotating a vector about an axis', 900, 420, azimuth=-110, elevation=25)
    u = tuple(c / math.sqrt(3) for c in (1, 1, 1))
    v = (1.6, 0, 0)
    path = [apply(axis_angle(u, 2 * math.pi * k / 72), v) for k in range(73)]
    m.line(path, 'w faint')
    m.arrow((0, 0, 0), tuple(2.4 * c for c in u), 'w')
    m.label(tuple(2.4 * c for c in u), 'axis û', 0, -10, cls='t')
    m.arrow((0, 0, 0), v, 'w thin')
    m.label(v, 'v', 10, 0, 'start')
    for degrees in (0, 60, 120, 180, 270):
        m.frame(f'θ = {degrees}°')
        p = apply(axis_angle(u, math.radians(degrees)), v)
        m.arrow((0, 0, 0), p, 'w')
        m.label(p, "v'", 10, 0, 'start')
    return m, ('q = (cos θ/2, û sin θ/2) turns v about the axis û by θ: the tip of v\' sweeps a circle round the axis '
               '(faint), on a cone. The half angles are why q and −q give the same rotation.')


@register('Quaternion product')
def quaternion_product():
    m = Model('Two rotations combined into one', 900, 420, azimuth=-35, elevation=22)
    R1 = rot('z', math.radians(90))
    R2 = rot('x', math.radians(90))
    R12 = matmul(R1, R2)
    for label, R in (('q₂ alone', R2), ('q₁ alone', R1), ('q₁q₂: q₂ first, then q₁', R12)):
        m.frame(label)
        craft(m, R)
        triad(m, R, length=1.6, names=('x', 'y', 'z'), cls='w thin')
    return m, ('Multiplying quaternions composes rotations, the right-hand one first. Here q₂ is 90° about x and q₁ is '
               '90° about z; the product is a single turn of 120° about the axis (1, 1, 1)/√3. Swapping the order '
               'gives a different result, as with matrices.')


def dh(theta, d, a, alpha):
    ct, st, ca, sa = math.cos(theta), math.sin(theta), math.cos(alpha), math.sin(alpha)
    return [[ct, -st * ca, st * sa, a * ct], [st, ct * ca, -ct * sa, a * st], [0, sa, ca, d], [0, 0, 0, 1]]


def mul4(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


@register('Denavit–Hartenberg transform')
def dh_arm():
    m = Model('A three-joint arm built from DH transforms', 900, 460, azimuth=-40, elevation=22)
    ground_grid(m, 1.5, 0)
    for label, q in (('home', (0, 0, 0)), ('pose 1', (0.6, 0.5, -0.9)), ('pose 2', (0.1, 1.0, -1.4)),
                     ('pose 3', (1.6, 0.3, 0.8))):
        m.frame(label)
        T = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
        joints = [(0, 0, 0)]
        params = ((q[0], 0.8, 0, math.pi / 2), (q[1], 0, 1.0, 0), (q[2], 0, 0.8, 0))
        for k, (theta, d, a, alpha) in enumerate(params):
            T = mul4(T, dh(theta, d, a, alpha))
            joints.append((T[0][3], T[1][3], T[2][3]))
            R = [[T[i][j] for j in range(3)] for i in range(3)]
            triad(m, R, joints[-1], 0.35, ('x', '', 'z') if k == 2 else ('', '', ''), 'w thin')
        m.line(joints, 'w heavy')
        for p in joints:
            m.point(p, 5)
    return m, ('Each joint contributes one A_i = Rot_z(θ_i) Trans_z(d_i) Trans_x(a_i) Rot_x(α_i); multiplying them '
               'places every link. The first joint turns about the vertical, the other two lift and bend the arm, '
               'which is why the first DH twist is 90°. Small triads are each link\'s frame.')


@register('Odometry')
def odometry():
    x = y = th = 0.0
    pts = [(0, 0, 0)]
    for k in range(200):
        dr = 0.02 + 0.012 * math.sin(k / 25)
        dl = 0.02 - 0.012 * math.sin(k / 25)
        ds, dth = (dr + dl) / 2, (dr - dl) / 0.2
        x += ds * math.cos(th + dth / 2)
        y += ds * math.sin(th + dth / 2)
        th += dth
        pts.append((x, y, th * 0.25))
    m, note = curve('Odometry: the path in position and heading', pts,
                    [((0, 0, 0), (0.6, 0, 0), 'x'), ((0, 0, 0), (0, 0.6, 0), 'y'), ((0, 0, 0), (0, 0, 0.6), 'θ')],
                    'Wheel distances integrated step by step: the bright curve is the robot\'s state (x, y, θ) with '
                    'heading drawn upwards; its floor shadow (dashed) is the path you would see from above. Heading '
                    'rises when the right wheel goes further, falls when the left does.', walls='floor')
    return m, note


@register('Microstepping')
def microstep():
    frames = []
    for steps in (1, 4, 16):
        size = 2 * math.pi / (4 * steps)        # electrical angle per microstep
        pts = []
        for k in range(257):                    # two electrical turns, finely, so each hold shows as a flat run
            th = 4 * math.pi * k / 256
            q = math.floor(th / size + 1e-9) * size
            if steps == 1:                      # wave drive: one coil at a time, full current
                ia, ib = round(math.cos(q)), round(math.sin(q))
            else:
                ia, ib = math.cos(q), math.sin(q)
            pts.append((3 * k / 256, ia, ib))
        frames.append((f'{steps} microstep{"s" if steps > 1 else ""} per step', pts))
    return curve('Coil currents as the rotor turns', None,
                 [((0, 0, 0), (3.3, 0, 0), 'electrical angle, two turns'), ((0, 0, 0), (0, 1.2, 0), 'I_A'),
                  ((0, 0, 0), (0, 0, 1.2), 'I_B')],
                 'The two coil currents (I_A, I_B) as the electrical angle advances along: with full steps the current '
                 'vector holds at one of four points and jumps a quarter turn; with microstepping it follows I cos θ '
                 'and I sin θ in smaller steps, so it turns smoothly and the path approaches a helix.', frames=frames)
