import math

from books import AOE, sources
from draw import Figure, arrow, circle, dot, flow, line, num, rect, sampled, text, wire
from page import eq, fig, p, table

LYNCH = '<em>Modern Robotics</em> (Lynch and Park)'
SICILIANO = '<em>Robotics: Modelling, Planning and Control</em> (Siciliano et al.)'

NAME = '24-robotics-dynamics-control'
TITLE = 'Robotics dynamics, trajectories and control'
LEDE = ('Manipulator Jacobians and singularities, Euler-Lagrange rigid-body dynamics, cubic and trapezoidal '
        'trajectory planning, and computed-torque, PID, LQR, and MPC feedback controllers.')

SOURCES = (
    ('jacobian', (f'{LYNCH} ch. 5', f'{SICILIANO} ch. 3')),
    ('dynamics', (f'{LYNCH} ch. 8', f'{SICILIANO} ch. 7')),
    ('trajectories', (f'{LYNCH} ch. 9', f'{SICILIANO} ch. 4')),
    ('control', (f'{LYNCH} ch. 11', f'{SICILIANO} ch. 8', f'{AOE} pp. 82–90')),
)


def box(f, x, y, w, h, label):
    rect(f, x, y, w, h)
    text(f, x + w / 2, y + h / 2 + 4, label, 'middle', 't s')


def jacobian_diagram():
    f = Figure(560, 210, '2-DOF planar arm sweeping from well-conditioned q2=90 deg to near-singular q2=10 deg')
    bx, by, l1, l2 = 120, 155, 130, 110
    jx, jy = bx + l1 * math.cos(math.radians(30)), by - l1 * math.sin(math.radians(30))
    dot(f, bx, by, 5)
    text(f, bx, by + 18, 'base q1', 'middle', 't s')
    line(f, bx, by, jx, jy, 'w bold')
    circle(f, jx, jy, 5, 'walker')
    text(f, jx, jy - 14, 'elbow q2 sweeps 90 -> 10 deg', 'middle', 't s')
    elbow_spin = sampled(
        f, 'elbowSweep',
        lambda t: f'transform:rotate({num(40 * (1 - math.cos(2 * math.pi * t / 6.0)))}deg)',
        6.0, samples=48, base='transform:rotate(0deg)',
    )
    f.add(f'<g class="{elbow_spin}" style="transform-origin:{num(jx)}px {num(jy)}px">')
    ex, ey = jx + l2 * math.cos(math.radians(-60)), jy - l2 * math.sin(math.radians(-60))
    line(f, jx, jy, ex, ey, 'w bold')
    dot(f, ex, ey, 5)
    arrow(f, ex, ey, ex + 52, ey - 28, 'w thin', 7)
    text(f, ex + 56, ey - 26, 'F, v = J qdot', 'start', 't s')
    f.add('</g>')
    text(f, 310, 190, 'Singular as sin(q2) -> 0: manipulability sqrt(det(J J^T)) collapses', 'middle', 't s')
    return f


def control_diagram():
    f = Figure(560, 150, 'Computed-torque inverse-dynamics control loop linearizes manipulator dynamics')
    box(f, 20, 50, 95, 42, 'q_d, qdot_d')
    wire(f, (115, 71), (155, 71))
    box(f, 155, 50, 110, 42, 'PD + qddot_d')
    wire(f, (265, 71), (305, 71))
    box(f, 305, 50, 115, 42, 'M(q)u + C + G')
    wire(f, (420, 71), (460, 71))
    box(f, 460, 50, 80, 42, 'Plant q')
    line(f, 500, 92, 500, 125)
    line(f, 500, 125, 210, 125)
    arrow(f, 210, 125, 210, 92)
    flow(f, [(500, 92), (500, 125), (210, 125), (210, 92)], period=1.5)
    text(f, 355, 138, 'State feedback (q, qdot)', 'middle', 't s')
    return f


def sections():
    out = [
        ('jacobian', 'Manipulator Jacobians, singularities, and statics', [
            fig(jacobian_diagram(), 'The manipulator Jacobian J(q) links joint rates to task-space twist and end-effector wrench to joint torque.'),
            p('Differentiating forward kinematics $x = f(q)$ yields the analytical Jacobian $J(q) = \\partial f / \\partial q$. '
              'By virtual work ($\\tau^T \\delta q = F^T \\delta x$), static joint torques balance an external end-effector '
              'force $F$ via the transpose Jacobian.'),
            eq('\\dot{x} = J(q)\\dot{q},\\qquad \\tau = J(q)^T F',
               'Jacobian velocity and force duality',
               'Maps joint velocity to task velocity and static wrench to required joint torque.'),
            p('<strong>Worked example:</strong> For a 2-link planar arm with $L_1 = L_2 = 0.5\\,\\mathrm{m}$ at '
              '$q_1 = 0$, $q_2 = \\pi/2$, the tip is at $(0.5, 0.5)\\,\\mathrm{m}$ and '
              '$J = \\begin{bmatrix}-0.5 & -0.5\\\\ 0.5 & 0\\end{bmatrix}$. Pushing in $+y$ with '
              '$F = [0, 20]^T\\,\\mathrm{N}$ requires $\\tau = J^T F = [10, 0]^T\\,\\mathrm{N\\cdot m}$. '
              '<strong>Try:</strong> Show that $\\det(J) = L_1 L_2 \\sin(q_2)$ vanishes at full extension $q_2 = 0$.'),
            eq('w(q) = \\sqrt{\\det\\!\\left(J(q) J(q)^T\\right)}',
               'Yoshikawa manipulability',
               'Scalar measure of distance from kinematic singularities (zero at singular poses).'),
        ]),
        ('dynamics', 'Euler-Lagrange rigid-body dynamics', [
            p('Joint accelerations couple through configuration-dependent inertia $M(q)$, Coriolis/centrifugal forces '
              '$C(q, \\dot{q})\\dot{q}$, and gravity $G(q)$.'),
            eq('M(q)\\ddot{q} + C(q, \\dot{q})\\dot{q} + G(q) = \\tau',
               'Manipulator equation of motion',
               'Standard rigid-body inverse and forward dynamics for serial mechanisms.'),
            p('<strong>Worked example:</strong> A single-link arm of inertia $I = 0.08\\,\\mathrm{kg\\cdot m^2}$, mass '
              '$m = 1.5\\,\\mathrm{kg}$, CoM $l_c = 0.25\\,\\mathrm{m}$ held horizontally ($\\theta = 0$) with '
              '$\\ddot{\\theta} = 4\\,\\mathrm{rad/s^2}$ needs $\\tau = 0.08(4) + 1.5(9.81)(0.25) = 0.32 + 3.68 = 4.00\\,\\mathrm{N\\cdot m}$. '
              '<strong>Try:</strong> Compute the holding torque when the link hangs straight down ($\\theta = -\\pi/2$).'),
        ]),
        ('trajectories', 'Smooth trajectory generation', [
            p('Step setpoints excite structural resonances and saturate current loops. Time-parameterized polynomials '
              'or trapezoidal velocity profiles bound velocity, acceleration, and jerk.'),
            eq('q(t) = a_0 + a_1 t + a_2 t^2 + a_3 t^3 + a_4 t^4 + a_5 t^5',
               'Quintic rest-to-rest trajectory',
               'Satisfies boundary position, velocity, and acceleration for zero-jerk steps at endpoints.'),
            p('<strong>Worked example:</strong> A symmetric trapezoidal profile moving $\\Delta q = 1.2\\,\\mathrm{rad}$ '
              'with $v_{max} = 1.0\\,\\mathrm{rad/s}$ and $a_{max} = 2.0\\,\\mathrm{rad/s^2}$ takes ramp time '
              '$t_a = v_{max}/a_{max} = 0.5\\,\\mathrm{s}$ and total time $T = \\Delta q / v_{max} + t_a = 1.7\\,\\mathrm{s}$. '
              '<strong>Try:</strong> Check when a move becomes triangular ($\\Delta q < v_{max}^2 / a_{max}$).'),
        ]),
        ('control', 'PID, computed-torque, LQR, and MPC', [
            fig(control_diagram(), 'Feedforward inverse dynamics cancels nonlinear coupling so the outer PD loop sees unit double integrators.'),
            eq('J = \\int_0^\\infty \\left(x^T Q x + u^T R u\\right)\\,dt,\\qquad u = -K x',
               'Linear Quadratic Regulator (LQR)',
               'Optimal state-feedback gain balancing tracking error (Q) against actuator effort (R).'),
            p('<strong>Worked example:</strong> With a 1-DOF joint model $I\\ddot{q} = \\tau$ ($I = 0.05\\,\\mathrm{kg\\cdot m^2}$) '
              'and PD gains $K_p = 4.5\\,\\mathrm{N\\cdot m/rad}$, $K_d = 0.9\\,\\mathrm{N\\cdot m\\cdot s/rad}$, natural '
              'frequency is $\\omega_n = \\sqrt{K_p/I} = 9.49\\,\\mathrm{rad/s}$ and damping $\\zeta = K_d/(2\\sqrt{K_p I}) = 0.95$. '
              '<strong>Try:</strong> Explain why MPC handles torque and joint-limit constraints explicitly whereas LQR does not.'),
            table(['Controller', 'Model needed', 'Constraint handling', 'Typical rate'],
                  ['Decentralized PID', 'None (empirical)', 'Anti-windup clamp only', '1–10 kHz'],
                  ['Computed Torque', 'Full M(q), C, G', 'Torque clamp post-law', '500 Hz–2 kHz'],
                  ['LQR', 'Linearized (A, B)', 'Indirect via R weighting', '200 Hz–2 kHz'],
                  ['MPC', 'Discrete dynamics', 'Explicit state/input bounds', '50–500 Hz']),
        ]),
    ]
    books = [LYNCH, SICILIANO, AOE]
    out.append(sources(out, SOURCES, books))
    return out
