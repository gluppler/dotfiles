//! Euler's formula summed from its series, and the impedance of R, L and C in series.
use std::f64::consts::PI;

/// e^(j theta) as 1 + j theta + (j theta)^2 / 2! + ...; each term is the last times j theta / k.
fn euler(theta: f64, terms: u32) -> (f64, f64) {
    let (mut re, mut im) = (1.0, 0.0);
    let (mut sum_re, mut sum_im) = (1.0, 0.0);
    for k in 1..terms {
        let k = k as f64;
        (re, im) = (-im * theta / k, re * theta / k);
        sum_re += re;
        sum_im += im;
    }
    (sum_re, sum_im)
}

fn main() {
    for theta in [PI / 3.0, 1.0, 2.5] {
        let (re, im) = euler(theta, 20);
        println!(
            "theta {theta:.4}: series {re:.6} + {im:.6}j, cos + j sin {:.6} + {:.6}j",
            theta.cos(),
            theta.sin()
        );
    }
    let (r, l, c) = (100.0_f64, 10e-6, 100e-9);
    println!("100 ohm, 10 uH and 100 nF in series:");
    for f in [1e3, 50e3, 500e3, 10e6] {
        let w = 2.0 * PI * f;
        let (x_l, x_c) = (w * l, 1.0 / (w * c));
        let x = x_l - x_c; // Z = R + j (omega L - 1 / (omega C))
        println!(
            "  {:8.0} kHz: X_L {x_l:9.2}, X_C {x_c:9.2}, |Z| {:9.2} ohm at {:6.1} deg",
            f / 1e3,
            r.hypot(x),
            x.atan2(r) * 180.0 / PI
        );
    }
}
