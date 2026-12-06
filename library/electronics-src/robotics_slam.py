import math

from books import AOE, sources
from draw import Figure, arrow, circle, dot, flow, line, num, path, rect, sampled, text, wire
from page import eq, fig, p, table

THRUN = '<em>Probabilistic Robotics</em> (Thrun, Burgard, and Fox)'
LYNCH = '<em>Modern Robotics</em> (Lynch and Park)'

NAME = '25-mobile-robotics-slam-planning'
TITLE = 'Mobile robotics localization, SLAM and planning'
LEDE = ('Ackermann and differential-drive kinematics, EKF/UKF/particle-filter localization, log-odds occupancy grids, '
        'pose-graph SLAM, and RRT*, Dynamic Window, Pure-Pursuit, and Stanley path-tracking controllers.')

SOURCES = (
    ('kinematics', (f'{LYNCH} ch. 13', f'{THRUN} ch. 5')),
    ('localization', (f'{THRUN} ch. 3, 4, 8',)),
    ('slam', (f'{THRUN} ch. 9, 10, 11',)),
    ('planning', (f'{LYNCH} ch. 10', f'{AOE} pp. 82–90')),
)


def box(f, x, y, w, h, label):
    rect(f, x, y, w, h)
    text(f, x + w / 2, y + h / 2 + 4, label, 'middle', 't s')


def pursuit_diagram():
    f = Figure(540, 200, 'Pure-pursuit lookahead L_d and robot tracking the circular arc toward waypoint')
    arc_pts = [
        (80 + 260 * (s := k / 24.0), 140 - 85 * (s ** 1.4))
        for k in range(25)
    ]
    path(f, 'M ' + ' L '.join(f'{num(x)} {num(y)}' for x, y in arc_pts), 'w curve')
    line(f, 80, 140, 410, 140, 'w thin faint')
    text(f, 418, 144, 'Heading', 'start', 't s')
    line(f, 80, 140, 340, 55, 'w thin dash')
    dot(f, 340, 55, 5)
    text(f, 348, 52, 'Target (L_d, alpha)', 'start', 't s')
    text(f, 195, 92, 'L_d', 'middle', 't s')
    mover = sampled(
        f, 'pursuitMove',
        lambda t: (
            f'transform:translate({num(260 * (t / 5.0))}px,{num(-85 * ((t / 5.0) ** 1.4))}px)'
            f' rotate({num(-24 * (t / 5.0))}deg)'
        ),
        5.0, samples=40, base='transform:translate(0px,0px)',
    )
    f.add(f'<g class="{mover}" style="transform-origin:80px 140px">')
    rect(f, 62, 128, 36, 24, 'shade')
    circle(f, 80, 140, 4, 'walker')
    f.add('</g>')
    text(f, 250, 178, 'Curvature kappa = 2 sin(alpha) / L_d', 'middle', 't s')
    return f


def slam_diagram():
    f = Figure(560, 150, 'SLAM front-end odometry/scan-match feeds back-end pose-graph optimization')
    box(f, 20, 50, 110, 42, 'Wheel / IMU')
    wire(f, (130, 71), (170, 71))
    box(f, 170, 50, 115, 42, 'EKF Predict')
    wire(f, (285, 71), (325, 71))
    box(f, 325, 50, 110, 42, 'LiDAR ICP')
    wire(f, (435, 71), (465, 71))
    box(f, 465, 50, 80, 42, 'Graph Opt')
    flow(f, [(130, 71), (170, 71)], period=1.3)
    flow(f, [(285, 71), (325, 71)], period=1.3)
    flow(f, [(435, 71), (465, 71)], period=1.3)
    line(f, 505, 92, 505, 125)
    line(f, 505, 125, 227, 125)
    arrow(f, 227, 125, 227, 92)
    flow(f, [(505, 92), (505, 125), (227, 125), (227, 92)], period=1.6)
    text(f, 365, 138, 'Loop-closure drift correction', 'middle', 't s')
    return f


def sections():
    out = [
        ('kinematics', 'Differential-drive and bicycle kinematics', [
            p('Wheeled mobile robots obey nonholonomic rolling-without-slipping constraints: a car-like Ackermann '
              'chassis cannot translate sideways instantaneously.'),
            eq('\\dot{x} = v\\cos\\theta,\\quad \\dot{y} = v\\sin\\theta,\\quad \\dot{\\theta} = \\frac{v}{L}\\tan\\delta',
               'Kinematic bicycle model',
               'Planar pose rate for wheelbase L and front steering angle delta.'),
            p('<strong>Worked example:</strong> At $v = 2.0\\,\\mathrm{m/s}$, wheelbase $L = 0.35\\,\\mathrm{m}$, and '
              'steering $\\delta = 0.25\\,\\mathrm{rad}$, yaw rate is $\\dot{\\theta} = (2.0/0.35)\\tan(0.25) = 1.46\\,\\mathrm{rad/s}$ '
              '(turning radius $R = v/\\dot{\\theta} = 1.37\\,\\mathrm{m}$). '
              '<strong>Try:</strong> Compare with a differential-drive robot of track width $b = 0.4\\,\\mathrm{m}$ and $v_R - v_L = 0.58\\,\\mathrm{m/s}$.'),
        ]),
        ('localization', 'EKF, UKF, and Monte Carlo particle filters', [
            p('Odometry integrates drift without bound; probabilistic filters fuse dead-reckoning motion predictions '
              'with exteroceptive landmark or scan measurements.'),
            eq('K_k = P_{k|k-1} H_k^T \\left(H_k P_{k|k-1} H_k^T + R_k\\right)^{-1}',
               'EKF Kalman gain',
               'Weights measurement residual against predicted state covariance P and sensor noise R.'),
            p('<strong>Worked example:</strong> If 1-D position variance after odometry prediction is '
              '$P_{k|k-1} = 0.16\\,\\mathrm{m^2}$ ($H=1$) and UWB/LiDAR variance is $R_k = 0.04\\,\\mathrm{m^2}$, '
              '$K_k = 0.16 / (0.16 + 0.04) = 0.80$, shrinking posterior variance to $(1 - 0.80)(0.16) = 0.032\\,\\mathrm{m^2}$. '
              '<strong>Try:</strong> Explain why a particle filter (AMCL) handles multi-modal global kidnap recovery better than a single-Gaussian EKF.'),
        ]),
        ('slam', 'Occupancy grids and pose-graph SLAM', [
            fig(slam_diagram(), 'Front-end local scan matching stays fast at 10–40 Hz while back-end loop closure removes accumulated drift.'),
            p('Static 2-D occupancy maps update each cell probabilistically in log-odds form so multiplicative Bayes '
              'updates reduce to integer or float additions.'),
            eq('l_t(m_i) = l_{t-1}(m_i) + \\log\\frac{p(m_i \\mid z_t, x_t)}{1 - p(m_i \\mid z_t, x_t)} - l_0',
               'Log-odds occupancy update',
               'Additive Bayesian cell update avoiding numerical underflow near 0 and 1.'),
            p('<strong>Worked example:</strong> With prior $l_0 = 0$ ($p = 0.5$), three independent LiDAR hits with '
              'sensor model $p(occ \\mid hit) = 0.7$ add $3 \\times \\ln(0.7/0.3) = 2.54$, giving posterior occupancy '
              '$1/(1 + e^{-2.54}) = 92.7\\%$. <strong>Try:</strong> Compute the posterior after two miss rays ($p = 0.35$).'),
        ]),
        ('planning', 'RRT*, Dynamic Window, Pure-Pursuit, and Stanley', [
            fig(pursuit_diagram(), 'Pure-pursuit fits a circular arc from the rear axle to a lookahead point at distance L_d.'),
            eq('\\kappa = \\frac{2\\sin\\alpha}{L_d},\\qquad \\delta = \\arctan\\!\\left(\\kappa L\\right)',
               'Pure-pursuit path tracking',
               'Computes curvature kappa and steering angle delta toward a lookahead point.'),
            p('<strong>Worked example:</strong> With lookahead $L_d = 1.5\\,\\mathrm{m}$, heading error $\\alpha = 0.20\\,\\mathrm{rad}$, '
              'and wheelbase $L = 0.35\\,\\mathrm{m}$, $\\kappa = 2\\sin(0.20)/1.5 = 0.265\\,\\mathrm{m^{-1}}$ and '
              '$\\delta = \\arctan(0.265 \\times 0.35) = 0.092\\,\\mathrm{rad}$ ($5.3^\\circ$). '
              '<strong>Try:</strong> Compare overshoot vs stability when halving $L_d$.'),
            table(['Planner / Tracker', 'Space', 'Optimality / Guarantee', 'Role'],
                  ['PRM / RRT*', 'Continuous C-space', 'Asymptotically optimal (RRT*)', 'Global kinodynamic/obstacle path'],
                  ['DWA', 'Velocity (v, omega)', 'Collision-free within braking horizon', 'Local reactive obstacle avoidance'],
                  ['Pure-Pursuit', 'Geometric lookahead', 'Simple tuning via L_d(v)', 'Smooth path following'],
                  ['Stanley', 'Front-axle cross-track', 'Exponential convergence of e_y', 'High-speed Ackermann tracking']),
        ]),
    ]
    books = [THRUN, LYNCH, AOE]
    out.append(sources(out, SOURCES, books))
    return out
