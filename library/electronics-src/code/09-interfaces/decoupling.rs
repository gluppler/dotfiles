// Real capacitors: impedance against frequency with ESR and ESL, the self-resonant frequency,
// and the load capacitors a crystal needs.
use std::f64::consts::PI;

const E12: [i32; 12] = [10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82]; // tenths of a pF, and ten times those

fn main() {
    let parts: [(&str, f64, f64, f64); 2] = [("100 nF", 100e-9, 1e-9, 0.02), ("10 uF", 10e-6, 2e-9, 0.005)];
    for (name, c, esl, esr) in parts {
        let f0 = 1.0 / (2.0 * PI * (esl * c).sqrt());
        println!("{}: ESL {:.0} nH, ESR {:.0} mohm, self-resonant at {:.3} MHz", name, esl * 1e9, esr * 1000.0, f0 / 1e6);
        for f in [1e5, 1e6, f0, 1e8, 1e9] {
            let w = 2.0 * PI * f;
            let x = w * esl - 1.0 / (w * c); // the reactance: negative is a capacitor, positive an inductor
            let z = (esr * esr + x * x).sqrt();
            let words = if x.abs() < 1e-9 {
                "only the ESR left"
            } else if x < 0.0 {
                "still a capacitor"
            } else {
                "now an inductor"
            };
            println!("  {:9.3} MHz: |Z| = {:9.4} ohm, {}", f / 1e6, z, words);
        }
    }
    let crystals: [(f64, f64); 4] = [(12.5, 4.0), (8.0, 4.0), (6.0, 3.0), (18.0, 4.0)];
    for (cl, stray) in crystals {
        let want = 2.0 * (cl - stray);
        let mut best = 0;
        for decade in [1, 10] {
            for e in E12 {
                if best == 0 || ((e * decade) as f64 - want * 10.0).abs() < (best as f64 - want * 10.0).abs() {
                    best = e * decade;
                }
            }
        }
        println!(
            "crystal C_L {:4.1} pF, {:.0} pF stray: C1 = C2 = 2 (C_L - C_stray) = {:4.1} pF, fit {:4.1} pF, giving {:5.2} pF",
            cl,
            stray,
            want,
            best as f64 / 10.0,
            best as f64 / 10.0 / 2.0 + stray
        );
    }
}
