//! Aliasing: where frequencies above half the sampling rate land, and samples that cannot
//! tell two sines apart.
use std::f64::consts::PI;

/// Rounding can leave a remainder such as -5e-16 where the answer is zero; show it as zero.
fn tidy(x: f64) -> f64 {
    if x.abs() < 1e-9 {
        0.0
    } else {
        x
    }
}

/// |f - k f_s| for the nearest whole k: the frequency the samples show.
fn alias(f: f64, fs: f64) -> f64 {
    let k = (f / fs + 0.5).floor();
    (f - k * fs).abs()
}

fn main() {
    let fs = 10e3;
    for f in [1e3, 4e3, 6e3, 9e3, 11e3, 21e3, 49e3] {
        println!("{:2.0} kHz sampled at {:.0} kHz looks like {:.0} kHz", f / 1e3, fs / 1e3, alias(f, fs) / 1e3);
    }
    for n in 0..6 {
        let a = (2.0 * PI * 1e3 * n as f64 / fs).sin();
        let b = (2.0 * PI * 11e3 * n as f64 / fs).sin();
        println!("sample {n}: 1 kHz gives {:7.4}, 11 kHz gives {:7.4}", tidy(a), tidy(b));
    }
    println!("to keep audio up to 20 kHz, sample faster than {:.0} kHz; CDs use 44.1 kHz", 2.0 * 20e3 / 1e3);
}
