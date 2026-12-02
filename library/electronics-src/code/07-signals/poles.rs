//! Poles of first- and second-order systems, their step responses, and the same poles sampled.
use std::f64::consts::PI;

fn main() {
    let (tau, gain) = (0.5, 2.0_f64);
    println!("first order, K = {gain:.0}, tau = {tau:.1} s: one pole, at s = {:.1}", -1.0 / tau);
    for t in [0.5, 1.0, 2.5_f64] {
        println!("  step response at {t:.1} s: {:.4}", gain * (1.0 - (-t / tau).exp()));
    }
    let (w0, period) = (10.0, 0.01); // rad/s, and a 10 ms sampling period for z = e^(sT)
    for zeta in [0.2, 0.7, 1.0, 2.0, -0.1_f64] {
        let (words, radius) = if zeta < 1.0 {
            let (re, im) = (-zeta * w0, w0 * (1.0 - zeta * zeta).sqrt());
            let overshoot = (-PI * zeta / (1.0 - zeta * zeta).sqrt()).exp() * 100.0;
            (format!("s = {re:.3} +- {im:.3}j, overshoot {overshoot:.1}%"), (re * period).exp())
        } else {
            let root = w0 * (zeta * zeta - 1.0).sqrt();
            let (a, b) = (-zeta * w0 + root, -zeta * w0 - root);
            // The slower pole is the larger z.
            (format!("s = {a:.3} and {b:.3}, no overshoot"), (a * period).exp())
        };
        let verdict = if radius < 1.0 { "stable" } else { "unstable" };
        println!("zeta {zeta:4.1}: {words}; |z| = {radius:.4}, {verdict}");
    }
}
