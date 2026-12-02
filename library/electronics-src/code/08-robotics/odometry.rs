//! Differential drive: wheel speeds to speed, turn rate and turning radius; then odometry
//! from encoder counts against the exact path, and the drift from a track width 2% wrong.
use std::f64::consts::PI;

const TRACK: f64 = 0.15; // m between the wheels

/// m per encoder count: a 65 mm wheel, 360 counts a turn.
fn per_count() -> f64 {
    PI * 0.065 / 360.0
}

/// Ten counts a period on each wheel for 50 periods, then 8 left and 12 right for 100.
fn odometry(track: f64) -> (f64, f64, f64) {
    let (mut x, mut y, mut theta) = (0.0_f64, 0.0_f64, 0.0_f64);
    for (left, right, periods) in [(10.0, 10.0, 50), (8.0, 12.0, 100)] {
        for _ in 0..periods {
            let (dl, dr) = (left * per_count(), right * per_count());
            let (ds, dtheta) = ((dr + dl) / 2.0, (dr - dl) / track);
            x += ds * (theta + dtheta / 2.0).cos(); // along the average heading
            y += ds * (theta + dtheta / 2.0).sin();
            theta += dtheta;
        }
    }
    (x, y, theta)
}

fn main() {
    for (vl, vr) in [(0.2, 0.2), (0.1, 0.2), (0.15, 0.25), (-0.1, 0.1_f64)] {
        let (v, w) = ((vr + vl) / 2.0, (vr - vl) / TRACK);
        let words = format!("v_l {vl:5.2}, v_r {vr:5.2} m/s: v = {v:.3} m/s, omega = {w:.3} rad/s");
        if vr == vl {
            println!("{words}, straight on");
        } else {
            println!("{words}, R = {:.3} m", TRACK / 2.0 * (vr + vl) / (vr - vl));
        }
    }
    let (x, y, theta) = odometry(TRACK);
    println!("odometry:  x {x:.4} m, y {y:.4} m, heading {:.3} degrees", theta * 180.0 / PI);
    // The exact path: 500 counts straight, then an arc of radius R through 400 counts' difference.
    let start = 500.0 * per_count();
    let radius = TRACK / 2.0 * (12.0 + 8.0) / (12.0 - 8.0);
    let turned = 100.0 * (12.0 - 8.0) * per_count() / TRACK;
    let (ex, ey) = (start + radius * turned.sin(), radius * (1.0 - turned.cos()));
    println!("exact arc: x {ex:.4} m, y {ey:.4} m, heading {:.3} degrees", turned * 180.0 / PI);
    println!("odometry is off by {:.4} mm", 1000.0 * ((x - ex) * (x - ex) + (y - ey) * (y - ey)).sqrt());
    let (wx, wy, wtheta) = odometry(TRACK * 1.02);
    println!(
        "with the track width taken 2% too wide: heading {:.3} degrees, off by {:.1} mm",
        wtheta * 180.0 / PI,
        1000.0 * ((wx - ex) * (wx - ex) + (wy - ey) * (wy - ey)).sqrt()
    );
}
