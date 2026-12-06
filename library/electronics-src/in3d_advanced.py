import math

from in3d import Model, curve, matmul, register, rot, triad

I3 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]


@register(('21-smith-chart', 'Reflection coefficient (Smith)'))
def smith_reflection_helix():
    pts = []
    disk = []
    for k in range(121):
        th = -2 * math.pi * k / 60
        pts.append((5.5 * k / 120, 0.7 * math.cos(th), 0.7 * math.sin(th)))
    for k in range(65):
        a = 2 * math.pi * k / 64
        disk.append((0.0, 1.4 * math.cos(a), 1.4 * math.sin(a)))
    m = Model('Complex reflection helix Gamma(z) on the Smith unit disk', 900, 420, azimuth=-38, elevation=24)
    m.line(disk, 'w thin dash')
    m.line(pts, 'w curve')
    m.line([(0.0, p[1], p[2]) for p in pts[:61]], 'w thin dots')
    m.arrow((0, 0, 0), (5.9, 0, 0), 'w thin')
    m.label((5.9, 0, 0), 'd (toward gen)', 0, -8, cls='t')
    m.arrow((0, 0, 0), (0, 1.5, 0), 'w thin')
    m.label((0, 1.5, 0), 'Re Gamma', 0, -8, cls='t')
    m.arrow((0, 0, 0), (0, 0, 1.5), 'w thin')
    m.label((0, 0, 1.5), 'Im Gamma', 0, -8, cls='t')
    return m, ('Moving toward the generator turns Gamma(z) clockwise in the complex plane at constant |Gamma|, '
               'tracing a right-handed helix whose projection onto z = 0 is a constant-VSWR circle.')


@register(('22-rf-and-em', 'Poynting vector'))
def poynting_tem_wave():
    m = Model('Orthogonal TEM wave: E(z), H(z) and power flux S = E x H', 900, 420, azimuth=-34, elevation=22)
    m.arrow((0, 0, 0), (6.4, 0, 0), 'w thin')
    m.label((6.4, 0, 0), 'S (+z)', 0, -8, cls='t')
    m.arrow((0, 0, 0), (0, 1.3, 0), 'w thin')
    m.label((0, 1.3, 0), 'H', 0, -8, cls='t')
    m.arrow((0, 0, 0), (0, 0, 1.3), 'w thin')
    m.label((0, 0, 1.3), 'E', 0, -8, cls='t')
    m.shared()
    for label, phase in (('0 deg', 0.0), ('90 deg', math.pi / 2), ('180 deg', math.pi)):
        m.frame(label)
        e_pts, h_pts = [], []
        for k in range(97):
            z = 6.0 * k / 96
            val = math.sin(2 * math.pi * 2 * k / 96 - phase)
            e_pts.append((z, 0.0, val))
            h_pts.append((z, val, 0.0))
        m.line(e_pts, 'w curve')
        m.line(h_pts, 'w dash')
        for k in range(0, 97, 8):
            m.arrow((e_pts[k][0], 0, 0), e_pts[k], 'w thin')
            m.arrow((h_pts[k][0], 0, 0), h_pts[k], 'w thin')
    return m, ('Electric field E lies in the vertical plane and magnetic field H lies in the horizontal plane; '
               'their right-hand cross product S = E x H carries electromagnetic energy along +z.')


@register(('23-verilog-and-fpgas', '3-input LUT mapping'))
def lut3_boolean_cube():
    m = Model('3-input LUT truth table on the Boolean unit cube', 900, 420, azimuth=-35, elevation=24)
    corners = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
    for a, b in ((p, q) for p in corners for q in corners if sum(abs(x - y) for x, y in zip(p, q)) == 1 and p < q):
        m.line([tuple(2 * u + 0.12 * (v - u) for u, v in zip(a, b)),
                tuple(2 * v - 0.12 * (v - u) for u, v in zip(a, b))], 'w faint')
    for k, name in enumerate(('A', 'B', 'C')):
        tip = tuple(2.5 if i == k else 0 for i in range(3))
        m.arrow((0, 0, 0), tip)
        m.label(tip, name, 0, -8, cls='t')
    funcs = (
        ('Majority 0xE8', lambda a, b, c: 1 if (a + b + c) >= 2 else 0),
        ('Odd parity 0x96', lambda a, b, c: a ^ b ^ c),
    )
    for label, fn in funcs:
        m.frame(label)
        for a, b, c in corners:
            p = (2 * a, 2 * b, 2 * c)
            bit = fn(a, b, c)
            m.point(p, 7, 'fill' if bit else 'w hollow')
            m.label((p[0] + 0.16, p[1], p[2] + 0.16), f'{bit}')
    return m, ('Each corner is one 3-bit address (A, B, C) into an 8-bit SRAM LUT. Filled corners output 1: '
               'majority turns on vertices with weight >= 2, while XOR forms a cube checkerboard.')


@register(('24-robotics-dynamics-control', 'Jacobian velocity and force duality'))
def jacobian_duality_3d():
    m = Model('2-link arm Jacobian and joint torque axis tau_z', 900, 420, azimuth=-35, elevation=28)
    triad(m, I3, (0, 0, 0), 0.7, ('x', 'y', 'tau_z'), 'w thin')
    m.shared()
    for label, q2_deg in (('q2 = 90 deg (well-conditioned)', 90), ('q2 = 12 deg (near-singular)', 12)):
        m.frame(label)
        p0 = (0.0, 0.0, 0.0)
        p1 = (1.5, 0.0, 0.0)
        q2 = math.radians(q2_deg)
        p2 = (1.5 + 1.2 * math.cos(q2), 1.2 * math.sin(q2), 0.0)
        m.line([p0, p1, p2], 'w bold')
        m.point(p1, 5)
        m.point(p2, 5)
        m.arrow(p0, (0, 0, 1.1 if q2_deg > 45 else 0.35), 'w')
        m.label((0, 0, 1.2), 'tau = J^T F', 0, -6, cls='t')
        m.arrow(p2, (p2[0] + 0.6, p2[1] + 0.6, 0.0), 'w')
        m.label((p2[0] + 0.6, p2[1] + 0.6, 0.0), 'F', 0, -8, cls='t')
    return m, ('End-effector wrench F projects through J^T onto vertical joint torque tau_z. Near full extension '
               '(q2 = 12 deg), radial force passes through the elbow axis and loses leverage.')


@register(('25-mobile-robotics-slam-planning', 'Kinematic bicycle model'))
def bicycle_se2_lift():
    pts = []
    rays = []
    for k in range(61):
        s = k / 60.0
        x = 5.0 * s
        y = 1.4 * math.sin(math.pi * s)
        theta = math.atan2(1.4 * math.pi * math.cos(math.pi * s), 5.0)
        pts.append((x, y, 0.9 * theta))
        if k in (15, 30, 45):
            rays.append(((x, y, 0.9 * theta), (2.5, 2.2, 0.0)))
    m = Model('SE(2) vehicle trajectory lifted by heading angle theta', 900, 420, azimuth=-38, elevation=24)
    m.line(pts, 'w curve')
    m.line([(p[0], p[1], -1.0) for p in pts], 'w thin dash')
    m.point((2.5, 2.2, 0.0), 5)
    m.label((2.5, 2.2, 0.0), 'landmark', 0, -10, cls='t')
    for a, b in rays:
        m.line([a, b], 'w thin dots')
    m.arrow((0, 0, -1.0), (5.5, 0, -1.0), 'w thin')
    m.label((5.5, 0, -1.0), 'x', 0, -8, cls='t')
    m.arrow((0, 0, -1.0), (0, 2.4, -1.0), 'w thin')
    m.label((0, 2.4, -1.0), 'y', 0, -8, cls='t')
    m.arrow((0, 0, -1.0), (0, 0, 1.3), 'w thin')
    m.label((0, 0, 1.3), 'theta', 0, -8, cls='t')
    return m, ('A mobile robot pose lives in SE(2) = (x, y, theta): lifting heading onto the vertical axis shows '
               'smooth turning while the floor projection (dashed) tracks ground motion toward landmarks.')


@register(('26-robotics-actuation-realtime', 'Park rotating-frame transform'))
def park_rotating_frame():
    pts = [(5.5 * k / 120, 1.1 * math.cos(2 * math.pi * 2 * k / 120), 1.1 * math.sin(2 * math.pi * 2 * k / 120))
           for k in range(121)]
    m = Model('Stator alpha-beta current helix and rotating (d, q) rotor frame', 900, 420, azimuth=-36, elevation=24)
    m.line(pts, 'w curve')
    m.arrow((0, 0, 0), (5.8, 0, 0), 'w thin')
    m.label((5.8, 0, 0), 'theta_e', 0, -8, cls='t')
    m.arrow((0, 0, 0), (0, 1.4, 0), 'w thin')
    m.label((0, 1.4, 0), 'i_alpha', 0, -8, cls='t')
    m.arrow((0, 0, 0), (0, 0, 1.4), 'w thin')
    m.label((0, 0, 1.4), 'i_beta', 0, -8, cls='t')
    m.shared()
    for label, x_pos, deg in (('theta_e = 0 deg', 0.0, 0), ('theta_e = 180 deg', 1.375, 180),
                              ('theta_e = 360 deg', 2.75, 360)):
        m.frame(label)
        R = rot('x', math.radians(deg))
        triad(m, R, (x_pos, 0, 0), 1.0, ('', 'd', 'q'), 'w')
    return m, ('Three-phase sinusoidal currents project onto the stationary (alpha, beta) circle as a helix; '
               'rotating the rotor-locked (d, q) triad synchronously turns AC currents into steady DC values.')
