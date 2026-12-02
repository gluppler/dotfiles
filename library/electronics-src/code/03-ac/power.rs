//! Real, reactive and apparent power in a load with a phase angle, and correcting its power factor.
use std::f64::consts::PI;

fn main() {
    let (v, f) = (230.0_f64, 50.0_f64);
    let (z_re, z_im) = (40.0_f64, 30.0_f64); // a motor-like load, resistive and inductive
    let z = z_re.hypot(z_im);
    let phi = z_im.atan2(z_re);
    let i = v / z;
    let (p, q, s) = (v * i * phi.cos(), v * i * phi.sin(), v * i);
    println!("{v:.0} V RMS across {z_re:.0} + {z_im:.0}j ohm: {i:.2} A, current lags by {:.2} deg", phi * 180.0 / PI);
    println!("  P {p:.1} W, Q {q:.1} var, S {s:.1} VA, power factor {:.3}", p / s);
    let cap = q / (2.0 * PI * f * v * v); // a capacitor whose reactive power cancels Q
    println!(
        "  {:.1} uF across it supplies the {q:.1} var; the line current falls to {:.2} A",
        cap * 1e6,
        p / v
    );
    for (name, angle) in [("a resistor", 0.0_f64), ("an ideal inductor", 90.0), ("equal R and X", 45.0)] {
        println!("  {name}: power factor {:.3}", (angle * PI / 180.0).cos());
    }
}
