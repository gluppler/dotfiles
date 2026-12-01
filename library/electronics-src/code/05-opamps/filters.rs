//! An inverting low-pass filter with gain, and Sallen-Key second-order low-pass filters.
use std::f64::consts::PI;

/// Rounding can leave a remainder such as -2e-15 where the answer is zero; show it as zero.
fn tidy(x: f64) -> f64 {
    if x.abs() < 1e-9 {
        0.0
    } else {
        x
    }
}

fn main() {
    let (rin, rf, cf) = (10e3_f64, 100e3_f64, 1.6e-9_f64);
    let fc = 1.0 / (2.0 * PI * rf * cf);
    println!("inverting low-pass, 100k over 10k with 1.6 nF: gain {:.0}, f_c {fc:.1} Hz", rf / rin);
    for ratio in [0.1, 1.0, 10.0_f64] {
        let mag = rf / rin / (1.0 + ratio * ratio).sqrt();
        println!("  {:7.1} Hz: gain {mag:6.3}, {:6.2} dB", ratio * fc, 20.0 * mag.log10());
    }
    let (r1, r2) = (10e3_f64, 10e3_f64);
    for (c1, c2) in [(10e-9_f64, 10e-9_f64), (20e-9, 10e-9), (40e-9, 10e-9)] {
        let root = (r1 * r2 * c1 * c2).sqrt();
        let fc = 1.0 / (2.0 * PI * root);
        let q = root / (c2 * (r1 + r2));
        println!(
            "Sallen-Key, 10k and 10k, C1 {:.0} nF, C2 {:.0} nF: f_c {fc:.1} Hz, Q {q:.3}",
            c1 * 1e9,
            c2 * 1e9
        );
        for ratio in [0.5, 1.0, 2.0, 10.0_f64] {
            let (re, im) = (1.0 - ratio * ratio, ratio / q); // H = 1 / (1 - x^2 + j x / Q), x = f / f_c
            println!("    at {ratio:4.1} f_c: {:7.2} dB", tidy(-10.0 * (re * re + im * im).log10()));
        }
    }
}
