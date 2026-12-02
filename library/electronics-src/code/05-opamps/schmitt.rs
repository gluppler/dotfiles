//! Schmitt trigger thresholds, and a noisy signal through a plain comparator and a Schmitt trigger.

fn main() {
    let (r1, r2, vsat) = (10e3_f64, 100e3_f64, 12.0_f64);
    let vt = r1 / r2 * vsat;
    println!("R1 10k, R2 100k, output +-{vsat:.0} V: thresholds +-{vt:.2} V, hysteresis {:.2} V", 2.0 * vt);

    let mut seed: u64 = 1;
    let (mut plain, mut plain_switches) = (-vsat, 0);
    let (mut schmitt, mut when) = (-vsat, Vec::new());
    for k in 0..800 {
        // Two periods of a triangle from -2 V to +2 V ...
        let phase = k % 400;
        let mut v = if phase < 200 { -2.0 + phase as f64 * 0.02 } else { 6.0 - phase as f64 * 0.02 };
        // ... plus repeatable noise of up to 0.5 V each way, from a linear congruential generator.
        seed = (seed * 1103515245 + 12345) % 2147483648;
        v += (seed as f64 / 2147483648.0 - 0.5) * 1.0;
        let level = if v > 0.0 { vsat } else { -vsat };
        if level != plain {
            plain = level;
            plain_switches += 1;
        }
        if (schmitt < 0.0 && v > vt) || (schmitt > 0.0 && v < -vt) {
            schmitt = -schmitt;
            when.push(k.to_string());
        }
    }
    println!("plain comparator: {plain_switches} switches");
    println!("Schmitt trigger: {} switches, at samples {}", when.len(), when.join(", "));
}
