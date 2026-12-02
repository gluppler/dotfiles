//! Open-loop gain, what negative feedback makes of it, and the limits set by bandwidth and slew rate.
use std::f64::consts::PI;

fn main() {
    let (a, rail) = (100000.0_f64, 12.0_f64);
    for diff in [1e-6, 10e-6, 100e-6, 1e-3] {
        let out = a * diff;
        println!(
            "open loop, inputs {:4.0} uV apart: A (v+ - v-) = {out:5.1} V, the output reaches {:4.1} V",
            diff * 1e6,
            out.min(rail)
        );
    }
    let beta = 0.01;
    for a in [1e3, 1e4, 1e5, 1e6_f64] {
        let gain = a / (1.0 + a * beta);
        println!(
            "A {a:7.0} with beta {beta:.2}: closed-loop gain {gain:.3}, {:.3}% short of 1 / beta",
            (1.0 / beta - gain) * beta * 100.0
        );
    }
    let gbw = 1e6;
    for gain in [1.0, 10.0, 100.0, 1000.0_f64] {
        println!("GBW 1 MHz at a gain of {gain:4.0}: bandwidth {:7.1} kHz", gbw / gain / 1e3);
    }
    let v_p = 5.0;
    for (name, slew) in [("LM358", 0.3e6), ("MCP6002", 0.6e6), ("NE5532", 9e6), ("TL072", 13e6_f64)] {
        println!(
            "{name:8} at {:4.1} V/us: a {v_p:.0} V peak sine is full size up to {:6.1} kHz",
            slew / 1e6,
            slew / (2.0 * PI * v_p) / 1e3
        );
    }
}
