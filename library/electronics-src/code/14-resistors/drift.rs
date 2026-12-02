// Resistance against temperature, R(T) = R0 (1 + alpha (T - 25 C)), and what it does to a 1:1
// divider. Separate parts may drift in opposite directions; the parts of a network drift together, so
// only their difference, the tracking, moves the ratio. Then the voltage coefficient, and a
// worst-case budget of tolerance, temperature and life drift for three kinds of part.

// Resistance at t C of a part that is r0 at 25 C, with a tempco in ppm per C.
fn r_at(r0: f64, ppm: f64, t: f64) -> f64 {
    r0 * (1.0 + ppm * 1e-6 * (t - 25.0))
}

fn main() {
    let temps = [-40, 25, 85, 125];
    let parts: Vec<String> = temps.iter().map(|&t| format!("{} C {:.1} ohm", t, r_at(10e3, 100.0, t as f64))).collect();
    println!("10 kohm at 100 ppm/C: {}", parts.join(", "));
    let networks: [(&str, f64, f64); 3] = [
        ("separate parts, +100 and -100 ppm/C", 100.0, -100.0),
        ("thin-film network, 25 ppm/C tracking to 2", 25.0, 23.0),
        ("foil network, 2 ppm/C tracking to 0.4", 2.0, 1.6),
    ];
    for (label, top, bottom) in networks {
        println!("{}:", label);
        for t in [-40, 85] {
            let (upper, lower) = (r_at(10e3, top, t as f64), r_at(10e3, bottom, t as f64));
            let ratio = lower / (upper + lower);
            println!("  at {:3} C the 1:1 divider gives {:.6}, {:.1} ppm off", t, ratio, (ratio - 0.5) / 0.5 * 1e6);
        }
    }
    for volts in [50, 200] {
        println!("5 ppm/V with {} V across it: {:.3}% lower", volts, 5e-6 * volts as f64 * 100.0);
    }
    println!("worst case from -40 to 85 C, the 65 C furthest from 25 C:");
    let kinds: [(&str, f64, f64, f64); 3] =
        [("thick film", 1.0, 100.0, 1.0), ("thin film", 0.1, 25.0, 0.25), ("metal foil", 0.01, 2.0, 0.02)];
    for (kind, tol, ppm, life) in kinds {
        let swing = ppm * 1e-6 * 65.0 * 100.0;
        println!("  {:<10}: {:.2}% tolerance + {:.4}% temperature + {:.2}% life = {:.4}%", kind, tol, swing, life,
                 tol + swing + life);
    }
}
