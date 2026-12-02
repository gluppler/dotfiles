//! A square wave rebuilt from its odd harmonics, and how a fast clock's harmonics fall off.
use std::f64::consts::PI;

/// 4/pi times the sum of sin(k w t) / k over the first `terms` odd k; t in periods.
fn partial(t: f64, terms: i32) -> f64 {
    let mut total = 0.0;
    for n in 0..terms {
        let k = (2 * n + 1) as f64;
        total += (2.0 * PI * k * t).sin() / k;
    }
    4.0 / PI * total
}

fn main() {
    for terms in [1, 3, 10, 50] {
        let mut peak: f64 = 0.0;
        for s in 1..500 {
            // the high half of the period
            peak = peak.max(partial(s as f64 / 1000.0, terms));
        }
        println!("{terms:2} odd harmonics: {:.4} mid-way along the high half, peak {peak:.4}", partial(0.25, terms));
    }
    println!("the peak settles near 1.18, not 1: the Gibbs overshoot never goes away");
    for k in [1, 3, 5, 7, 9, 21, 99] {
        println!("a 10 MHz clock's harmonic {k:2}, at {:4} MHz: {:6.1} dB", 10 * k, 20.0 * (1.0 / k as f64).log10());
    }
}
