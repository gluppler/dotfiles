// A touch pad charged through 1 Mohm: the time to reach the input threshold, t = R C ln(V / (V
// - V_th)), counted by a 40 MHz clock, for the pad alone and with fingers of different sizes;
// and how a higher threshold widens the gap.

fn main() {
    let (r, period): (f64, f64) = (1e6, 25e-9); // ohms, and the clock
    let pad: f64 = 10e-12; // farads, the pad alone
    for (threshold, words) in [(0.5f64, "half the supply"), (0.7f64, "a Schmitt input's 0.7 of the supply")] {
        println!("threshold {}: ln(1 / (1 - {:.1})) = {:.4}", words, threshold, (1.0 / (1.0 - threshold)).ln());
        let alone = (r * pad * (1.0 / (1.0 - threshold)).ln() / period) as i32;
        for finger in [0.0, 2e-12, 5e-12, 10e-12] {
            let t = r * (pad + finger) * (1.0 / (1.0 - threshold)).ln();
            let counts = (t / period) as i32; // whole clock periods before the input reads high
            println!(
                "  {:2.0} pF: {:6.3} us, {:3} counts, {:3} more than alone",
                (pad + finger) * 1e12,
                t * 1e6,
                counts,
                counts - alone
            );
        }
    }
}
