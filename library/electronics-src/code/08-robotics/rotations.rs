//! Rotations in three dimensions: roll, pitch and yaw as matrices, the angles read back,
//! gimbal lock, and quaternions: rotating a vector, chaining rotations, and slerp.
use std::f64::consts::PI;

type M3 = [[f64; 3]; 3];
type Quat = [f64; 4]; // w, x, y, z

/// Rounding can leave a remainder such as -1e-16 where the answer is zero; show it as zero.
fn tidy(x: f64) -> f64 {
    if x.abs() < 1e-9 {
        0.0
    } else {
        x
    }
}

/// The basic rotation about axis 0 (x), 1 (y) or 2 (z).
fn axis_matrix(axis: usize, degrees: f64) -> M3 {
    let a = degrees * PI / 180.0;
    let (c, s) = (a.cos(), a.sin());
    match axis {
        0 => [[1.0, 0.0, 0.0], [0.0, c, -s], [0.0, s, c]],
        1 => [[c, 0.0, s], [0.0, 1.0, 0.0], [-s, 0.0, c]],
        _ => [[c, -s, 0.0], [s, c, 0.0], [0.0, 0.0, 1.0]],
    }
}

fn multiply(a: &M3, b: &M3) -> M3 {
    let mut out = [[0.0; 3]; 3];
    for i in 0..3 {
        for j in 0..3 {
            let mut total = 0.0;
            for k in 0..3 {
                total += a[i][k] * b[k][j];
            }
            out[i][j] = total;
        }
    }
    out
}

/// R = Rz(yaw) Ry(pitch) Rx(roll), in degrees.
fn attitude(roll: f64, pitch: f64, yaw: f64) -> M3 {
    multiply(&axis_matrix(2, yaw), &multiply(&axis_matrix(1, pitch), &axis_matrix(0, roll)))
}

/// The largest difference between two matrices' entries.
fn difference(a: &M3, b: &M3) -> f64 {
    let mut most: f64 = 0.0;
    for i in 0..3 {
        for j in 0..3 {
            most = most.max((a[i][j] - b[i][j]).abs());
        }
    }
    most
}

/// q = (cos(theta/2), u sin(theta/2)) for a unit axis u.
fn quaternion(u: [f64; 3], degrees: f64) -> Quat {
    let half = degrees * PI / 180.0 / 2.0;
    let s = half.sin();
    [half.cos(), u[0] * s, u[1] * s, u[2] * s]
}

/// (w1 w2 - v1 . v2, w1 v2 + w2 v1 + v1 x v2)
fn qmul(a: Quat, b: Quat) -> Quat {
    let [w1, x1, y1, z1] = a;
    let [w2, x2, y2, z2] = b;
    [
        w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2,
        w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2,
        w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2,
        w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2,
    ]
}

/// v' = q v q*, with v written as the quaternion (0, v).
fn rotate(q: Quat, v: [f64; 3]) -> [f64; 3] {
    let [_, x, y, z] = qmul(qmul(q, [0.0, v[0], v[1], v[2]]), [q[0], -q[1], -q[2], -q[3]]);
    [x, y, z]
}

/// Along the sphere of unit quaternions, from a at t = 0 to b at t = 1.
fn slerp(a: Quat, b: Quat, t: f64) -> Quat {
    let angle = (a[0] * b[0] + a[1] * b[1] + a[2] * b[2] + a[3] * b[3]).acos();
    let (wa, wb) = (((1.0 - t) * angle).sin() / angle.sin(), (t * angle).sin() / angle.sin());
    [wa * a[0] + wb * b[0], wa * a[1] + wb * b[1], wa * a[2] + wb * b[2], wa * a[3] + wb * b[3]]
}

fn main() {
    let r = attitude(10.0, 20.0, 30.0);
    println!("R = Rz(30) Ry(20) Rx(10):");
    for row in &r {
        println!("  [{:8.4} {:8.4} {:8.4}]", tidy(row[0]), tidy(row[1]), tidy(row[2]));
    }
    let roll = r[2][1].atan2(r[2][2]) * 180.0 / PI;
    let pitch = (-r[2][0]).atan2((r[0][0] * r[0][0] + r[1][0] * r[1][0]).sqrt()) * 180.0 / PI;
    let yaw = r[1][0].atan2(r[0][0]) * 180.0 / PI;
    println!("angles read back from R: roll {roll:.4}, pitch {pitch:.4}, yaw {yaw:.4}");
    for pitch in [80, 89, 90] {
        let gap = difference(&attitude(30.0, pitch as f64, 10.0), &attitude(50.0, pitch as f64, 30.0));
        println!("pitch {pitch}: roll 30, yaw 10 and roll 50, yaw 30 differ by up to {gap:.4}");
    }
    println!("at pitch 90 only roll - yaw matters: a degree of freedom is lost, which is gimbal lock");
    let qz = quaternion([0.0, 0.0, 1.0], 90.0);
    let v = rotate(qz, [1.0, 0.0, 0.0]);
    println!(
        "q for 90 degrees about z: ({:.4}, {:.4}, {:.4}, {:.4}); q v q* turns (1, 0, 0) to ({:.4}, {:.4}, {:.4})",
        qz[0],
        qz[1],
        qz[2],
        qz[3],
        tidy(v[0]),
        tidy(v[1]),
        tidy(v[2])
    );
    let qx = quaternion([1.0, 0.0, 0.0], 90.0);
    let both = qmul(qx, qz); // first about z, then about x: the later rotation goes on the left
    let v = rotate(both, [1.0, 0.0, 0.0]);
    let m = multiply(&axis_matrix(0, 90.0), &axis_matrix(2, 90.0));
    println!(
        "90 about z, then 90 about x: qx qz gives ({:.4}, {:.4}, {:.4}), Rx Rz gives ({:.4}, {:.4}, {:.4})",
        tidy(v[0]),
        tidy(v[1]),
        tidy(v[2]),
        tidy(m[0][0]),
        tidy(m[1][0]),
        tidy(m[2][0])
    );
    let length = (both[0] * both[0] + both[1] * both[1] + both[2] * both[2] + both[3] * both[3]).sqrt();
    println!("qx qz = ({:.4}, {:.4}, {:.4}, {:.4}), length {length:.6}", both[0], both[1], both[2], both[3]);
    for t in [0.0, 0.25, 0.5, 0.75, 1.0_f64] {
        let q = slerp([1.0, 0.0, 0.0, 0.0], qz, t);
        println!(
            "slerp to qz, t = {t:.2}: ({:.4}, {:.4}, {:.4}, {:.4}), {:7.4} degrees about z",
            q[0],
            tidy(q[1]),
            tidy(q[2]),
            q[3],
            2.0 * q[0].acos() * 180.0 / PI
        );
    }
}
