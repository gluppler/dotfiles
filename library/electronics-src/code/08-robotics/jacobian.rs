//! The Jacobian of a two-link arm: tip velocity from joint speeds, checked by moving the
//! joints a little; joint torques from a force at the tip; the determinant near a singularity;
//! and the same arm built from Denavit-Hartenberg transforms.
use std::f64::consts::PI;

const L1: f64 = 1.0; // link lengths, m
const L2: f64 = 0.8;

type M4 = [[f64; 4]; 4];

/// Rounding can leave a remainder such as -1e-16 where the answer is zero; show it as zero.
fn tidy(x: f64) -> f64 {
    if x.abs() < 1e-9 {
        0.0
    } else {
        x
    }
}

fn forward(t1: f64, t2: f64) -> (f64, f64) {
    (L1 * t1.cos() + L2 * (t1 + t2).cos(), L1 * t1.sin() + L2 * (t1 + t2).sin())
}

fn jacobian(t1: f64, t2: f64) -> [[f64; 2]; 2] {
    let (s1, c1, s12, c12) = (t1.sin(), t1.cos(), (t1 + t2).sin(), (t1 + t2).cos());
    [[-L1 * s1 - L2 * s12, -L2 * s12], [L1 * c1 + L2 * c12, L2 * c12]]
}

/// One link's Denavit-Hartenberg transform.
fn dh(theta: f64, d: f64, a: f64, alpha: f64) -> M4 {
    let (ct, st, ca, sa) = (theta.cos(), theta.sin(), alpha.cos(), alpha.sin());
    [[ct, -st * ca, st * sa, a * ct], [st, ct * ca, -ct * sa, a * st], [0.0, sa, ca, d], [0.0, 0.0, 0.0, 1.0]]
}

fn multiply(a: &M4, b: &M4) -> M4 {
    let mut out = [[0.0; 4]; 4];
    for i in 0..4 {
        for j in 0..4 {
            let mut total = 0.0;
            for k in 0..4 {
                total += a[i][k] * b[k][j];
            }
            out[i][j] = total;
        }
    }
    out
}

fn main() {
    let (t1, t2) = (30.0 * PI / 180.0, 60.0 * PI / 180.0);
    let j = jacobian(t1, t2);
    println!(
        "theta1 30, theta2 60 degrees: J = [[{:.4}, {:.4}], [{:.4}, {:.4}]]",
        tidy(j[0][0]),
        tidy(j[0][1]),
        tidy(j[1][0]),
        tidy(j[1][1])
    );
    let (w1, w2) = (0.5, -0.2); // joint speeds, rad/s
    let (vx, vy) = (j[0][0] * w1 + j[0][1] * w2, j[1][0] * w1 + j[1][1] * w2);
    let h = 0.0001; // seconds: move the joints this long either way and see where the tip goes
    let (ax, ay) = forward(t1 - w1 * h, t2 - w2 * h);
    let (bx, by) = forward(t1 + w1 * h, t2 + w2 * h);
    println!(
        "joints at 0.5 and -0.2 rad/s: J w = ({vx:.4}, {vy:.4}) m/s; moving the joints: ({:.4}, {:.4}) m/s",
        (bx - ax) / (2.0 * h),
        (by - ay) / (2.0 * h)
    );
    let (fx, fy) = (0.0, -10.0); // a load pulling the tip down
    println!(
        "10 N pulling the tip down: J^T F = ({:.4}, {:.4}) N m at the joints",
        tidy(j[0][0] * fx + j[1][0] * fy),
        tidy(j[0][1] * fx + j[1][1] * fy)
    );
    for degrees in [60, 10, 1, 0] {
        let j = jacobian(t1, degrees as f64 * PI / 180.0);
        let det = j[0][0] * j[1][1] - j[0][1] * j[1][0];
        let formula = L1 * L2 * (degrees as f64 * PI / 180.0).sin();
        if det.abs() < 1e-9 {
            println!(
                "theta2 {degrees:2}: det J = {:.6}, l1 l2 sin(theta2) = {:.6}: a singularity, the arm straight out",
                tidy(det),
                tidy(formula)
            );
            continue;
        }
        // Joint speeds for the tip to move at 0.1 m/s along x: w = J^-1 v.
        let (w1, w2) = (j[1][1] * 0.1 / det, -j[1][0] * 0.1 / det);
        println!(
            "theta2 {degrees:2}: det J = {det:.6}, l1 l2 sin(theta2) = {formula:.6}; 0.1 m/s along x takes {:8.4} and \
             {:8.4} rad/s",
            tidy(w1),
            tidy(w2)
        );
    }
    let tip = multiply(&dh(t1, 0.0, L1, 0.0), &dh(t2, 0.0, L2, 0.0));
    let (x, y) = forward(t1, t2);
    println!(
        "A1 A2 times the origin: ({:.4}, {:.4}, {:.4}); forward kinematics: ({x:.4}, {y:.4})",
        tip[0][3],
        tip[1][3],
        tidy(tip[2][3])
    );
}
