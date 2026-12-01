//! The resonant frequency, damping ratio and quality factor of a series RLC circuit.
use std::f64::consts::PI;

fn main() {
    let (l, c) = (10e-6_f64, 100e-9_f64);
    let w0 = 1.0 / (l * c).sqrt();
    let f0 = w0 / (2.0 * PI);
    println!(
        "10 uH and 100 nF: omega_0 {w0:.0} rad/s, f_0 {:.3} kHz, sqrt(L/C) {:.2} ohm",
        f0 / 1e3,
        (l / c).sqrt()
    );
    for r in [1.0, 5.0, 20.0, 50.0_f64] {
        let zeta = r / 2.0 * (c / l).sqrt();
        let q = 1.0 / (2.0 * zeta);
        let kind = if (zeta - 1.0).abs() < 1e-9 {
            "critically damped".to_string()
        } else if zeta < 1.0 {
            format!("rings at {:.3} kHz", f0 * (1.0 - zeta * zeta).sqrt() / 1e3)
        } else {
            "overdamped".to_string()
        };
        println!("  R {r:4.0} ohm: zeta {zeta:.3}, Q {q:6.2}, bandwidth {:7.3} kHz, {kind}", f0 / q / 1e3);
    }
}
