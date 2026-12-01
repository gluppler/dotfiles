//! How long is a rising edge, and how long can a trace be before it acts as a transmission line?

const C0: f64 = 299_792_458.0; // speed of light in vacuum, m/s

/// Delay per metre, spatial length of the rising edge, and the longest lumped trace.
fn edge(rise: f64, er_eff: f64) -> (f64, f64, f64) {
    let delay = er_eff.sqrt() / C0;
    let length = rise / delay;
    (delay, length, length / 6.0)
}

fn main() {
    for rise in [1e-9, 0.5e-9, 0.1e-9] {
        println!(
            "rise time {:.0} ps: knee {:.2} GHz, bandwidth {:.2} GHz",
            rise * 1e12,
            0.5 / rise / 1e9,
            0.35 / rise / 1e9
        );
        for (name, er_eff) in [("outer", 3.0), ("inner", 4.3)] {
            let (delay, length, lumped) = edge(rise, er_eff);
            println!(
                "  {name} layer: {:.2} ps/mm, edge {:.1} mm, lumped below {:.1} mm",
                delay * 1e9,
                length * 1e3,
                lumped * 1e3
            );
        }
    }
}
