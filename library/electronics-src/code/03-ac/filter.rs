//! RC low-pass and high-pass filters swept through the corner frequency, and decibels.
use std::f64::consts::PI;

fn main() {
    let (r, c) = (1.6e3_f64, 100e-9_f64);
    let fc = 1.0 / (2.0 * PI * r * c);
    println!("1.6k and 100 nF: f_c = {fc:.1} Hz");
    for f in [10.0, 100.0, fc, 10e3, 100e3] {
        let x = 2.0 * PI * f * r * c; // omega R C, which is f / f_c
        let low = 1.0 / (1.0 + x * x).sqrt();
        let high = x / (1.0 + x * x).sqrt();
        let angle = x.atan() * 180.0 / PI;
        println!(
            "  {f:8.1} Hz: low-pass {:8.3} dB at {:6.1} deg, high-pass {:8.3} dB at {:5.1} deg",
            20.0 * low.log10(),
            -angle,
            20.0 * high.log10(),
            90.0 - angle
        );
    }
    for ratio in [2.0, 10.0, 0.5, 0.1, 1.0 / 2.0_f64.sqrt()] {
        println!(
            "ratio {ratio:.3}: {:7.2} dB as voltages, {:7.2} dB as powers",
            20.0 * ratio.log10(),
            10.0 * ratio.log10()
        );
    }
}
