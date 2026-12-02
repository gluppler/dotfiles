// A chip resistor at high frequency: R in series with its inductance L, with capacitance C across
// both, so Z = (R + j w L) / (1 - w^2 L C + j w R C). Low values turn inductive, high values
// capacitive, and a value near sqrt(L / C) stays flat the longest. Then a leaded 22 Mohm part with
// 0.5 pF across it.
use std::f64::consts::PI;

const L: f64 = 0.5e-9; // about right for an 0603 part: 0.5 nH,
const C: f64 = 0.05e-12; // and 0.05 pF across it

// Magnitude and phase in degrees of the impedance at frequency f.
fn z(r: f64, f: f64) -> (f64, f64) {
    let w = 2.0 * PI * f;
    let (a, b) = (r, w * L);
    let (c, d) = (1.0 - w * w * L * C, w * r * C);
    let mag = (a * a + b * b).sqrt() / (c * c + d * d).sqrt();
    (mag, (b.atan2(a) - d.atan2(c)) * 180.0 / PI)
}

// No minus sign on a value that prints as 0.0.
fn tidy(x: f64) -> f64 {
    if x.abs() < 0.05 { 0.0 } else { x }
}

fn main() {
    let rs: [f64; 6] = [1.0, 10.0, 100.0, 1e3, 10e3, 1e6];
    println!("sqrt(L / C) = {:.1} ohm", (L / C).sqrt());
    println!("|Z| / R and phase in degrees at 1 MHz, 10 MHz, 100 MHz, 1 GHz and 3 GHz:");
    for r in rs {
        let mut row = format!("{:8.0} ohm", r);
        for f in [1e6, 1e7, 1e8, 1e9, 3e9] {
            let (mag, phase) = z(r, f);
            row += &format!("  {:6.3} {:6.1}", mag / r, tidy(phase));
        }
        println!("{}", row);
    }
    for r in rs {
        let (f_l, f_c) = (r / (2.0 * PI * L), 1.0 / (2.0 * PI * r * C));
        if (f_l - f_c).abs() < 1e-9 * f_l {
            println!("{:8.0} ohm: both corners at {:.1} MHz, and their first effects cancel", r, f_l / 1e6);
        } else if f_l < f_c {
            println!("{:8.0} ohm: turns inductive from R / (2 pi L) = {:.1} MHz", r, f_l / 1e6);
        } else {
            println!("{:8.0} ohm: turns capacitive from 1 / (2 pi R C) = {:.1} MHz", r, f_c / 1e6);
        }
    }
    let (r, c) = (22e6, 0.5e-12);
    println!("22 Mohm with 0.5 pF across it: the capacitor's reactance falls to a tenth of R at {:.1} kHz",
             10.0 / (2.0 * PI * r * c) / 1e3);
}
