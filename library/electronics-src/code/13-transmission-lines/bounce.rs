//! A step launched into a line, bouncing between source and load: the lattice diagram as a loop.

fn gamma(r: f64, z0: f64) -> f64 {
    (r - z0) / (r + z0)
}

/// Far-end voltage after each arrival at the load: at 1, 3, 5, ... times the line delay.
fn bounce(vs: f64, rs: f64, z0: f64, rl: f64, arrivals: usize) -> Vec<f64> {
    let (gs, gl) = (gamma(rs, z0), gamma(rl, z0));
    let mut wave = vs * z0 / (rs + z0); // the source sees Z0 until the first reflection returns
    let mut v_load = 0.0;
    let mut out = Vec::with_capacity(arrivals);
    for _ in 0..arrivals {
        v_load += wave * (1.0 + gl); // incident plus reflected, at the load
        wave *= gl * gs; // back to the source and reflected again
        out.push(v_load);
    }
    out
}

fn main() {
    let cases = [
        ("unterminated (10 ohm driver, open end)", 10.0, 1e9),
        ("series-terminated (10 ohm driver + 40 ohm)", 50.0, 1e9),
        ("end-terminated (10 ohm driver, 50 ohm at the end)", 10.0, 50.0),
    ];
    println!("3.3 V step into a 50 ohm line, 1 ns long; far-end voltage at 1, 3, 5, 7 and 9 ns:");
    for (name, rs, rl) in cases {
        let volts: Vec<String> = bounce(3.3, rs, 50.0, rl, 5).iter().map(|v| format!("{v:.3}")).collect();
        println!("  {name}: {} V", volts.join(" "));
    }
}
