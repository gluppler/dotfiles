//! A two-link arm: forward kinematics, inverse kinematics with both elbow solutions,
//! and each solution run forwards again to check it reaches the target.
use std::f64::consts::PI;

const L1: f64 = 1.0; // link lengths, m
const L2: f64 = 0.8;

fn forward(t1: f64, t2: f64) -> (f64, f64) {
    (L1 * t1.cos() + L2 * (t1 + t2).cos(), L1 * t1.sin() + L2 * (t1 + t2).sin())
}

/// Joint angles in radians that put the tip at (x, y); None if out of reach.
/// elbow +1 bends the elbow below the line from base to tip, -1 above it.
fn solve(x: f64, y: f64, elbow: f64) -> Option<(f64, f64)> {
    let c = (x * x + y * y - L1 * L1 - L2 * L2) / (2.0 * L1 * L2);
    if c.abs() > 1.0 {
        return None;
    }
    let t2 = (elbow * (1.0 - c * c).sqrt()).atan2(c);
    let t1 = y.atan2(x) - (L2 * t2.sin()).atan2(L1 + L2 * t2.cos());
    Some((t1, t2))
}

fn main() {
    let (x, y) = forward(35.0 * PI / 180.0, 70.0 * PI / 180.0);
    println!("forward: theta1 35, theta2 70 degrees put the tip at ({x:.4}, {y:.4})");
    for (x, y) in [(x, y), (1.2, 0.6), (0.3, -0.4), (2.0, 0.5)] {
        for elbow in [1.0, -1.0] {
            let Some((t1, t2)) = solve(x, y, elbow) else {
                println!(
                    "({x:.4}, {y:.4}): out of reach, {:.4} m away against l1 + l2 = {:.1} m",
                    (x * x + y * y).sqrt(),
                    L1 + L2
                );
                break;
            };
            let (fx, fy) = forward(t1, t2);
            println!(
                "({x:.4}, {y:.4}) elbow {}: theta1 {:9.4}, theta2 {:9.4} degrees; forwards again: ({fx:.4}, {fy:.4})",
                if elbow > 0.0 { "down" } else { "up  " },
                t1 * 180.0 / PI,
                t2 * 180.0 / PI
            );
        }
    }
}
