//! A sine wave's numbers, and RMS found by averaging the square over one period.
use std::f64::consts::PI;

/// One period of a wave of peak 1, at x from 0 to 1.
fn wave(kind: u32, x: f64) -> f64 {
    match kind {
        0 => (2.0 * PI * x).sin(),
        1 => {
            if x < 0.5 {
                1.0
            } else {
                -1.0
            }
        }
        _ => {
            if x < 0.5 {
                4.0 * x - 1.0
            } else {
                3.0 - 4.0 * x
            }
        }
    }
}

/// The square root of the mean of v^2, by the midpoint rule.
fn rms(kind: u32, samples: u32) -> f64 {
    let mut total = 0.0;
    for k in 0..samples {
        let x = wave(kind, (k as f64 + 0.5) / samples as f64);
        total += x * x;
    }
    (total / samples as f64).sqrt()
}

fn main() {
    let (v_rms, f) = (230.0_f64, 50.0_f64);
    let v_p = v_rms * 2.0_f64.sqrt();
    println!(
        "mains, {v_rms:.0} V RMS at {f:.0} Hz: V_p {v_p:.1} V, V_pp {:.1} V, omega {:.2} rad/s, T {:.0} ms",
        2.0 * v_p,
        2.0 * PI * f,
        1.0 / f * 1e3
    );
    let phase = 30.0;
    for t in [0.0, 2.5e-3, 5e-3, 10e-3] {
        println!(
            "  with a {phase:.0} deg phase, at {:.1} ms: {:.1} V",
            t * 1e3,
            v_p * (2.0 * PI * f * t + phase * PI / 180.0).sin()
        );
    }
    let exact = [1.0 / 2.0_f64.sqrt(), 1.0, 1.0 / 3.0_f64.sqrt()];
    for (kind, name) in ["sine", "square", "triangle"].iter().enumerate() {
        println!(
            "RMS of a {name} of peak 1: {:.6} from 1000 samples, exactly {:.6}",
            rms(kind as u32, 1000),
            exact[kind]
        );
    }
}
