// A real capacitor: its capacitance C in series with an inductance ESL, from its terminations and
// mounting, and a resistance ESR, from its plates and the losses of its dielectric:
// Z = ESR + j (w ESL - 1 / (w C)). Below the self-resonant frequency f0 = 1 / (2 pi sqrt(ESL C)) it acts
// as a capacitor, at f0 only the ESR is left, and above it acts as an inductor. The dissipation factor
// tan d = w C ESR is the share of energy lost each cycle.
use std::f64::consts::PI;

fn main() {
    let parts: [(&str, f64, f64, f64); 6] = [
        ("10 nF with 1 nH", 10e-9, 1.0e-9, 0.050),
        ("100 nF X7R 0402", 100e-9, 0.4e-9, 0.030),
        ("1 uF X7R 0603", 1e-6, 0.6e-9, 0.010),
        ("10 uF X5R 0805", 10e-6, 0.8e-9, 0.005),
        ("100 uF aluminium can", 100e-6, 4.0e-9, 0.150),
        ("100 uF polymer", 100e-6, 2.0e-9, 0.015),
    ];
    let freqs: [f64; 5] = [1e4, 1e5, 1e6, 1e7, 1e8];
    println!("part                   f0 MHz      10 kHz     100 kHz       1 MHz      10 MHz     100 MHz");
    for (name, c, esl, esr) in parts {
        let f0 = 1.0 / (2.0 * PI * (esl * c).sqrt());
        let mut row = format!("{:<20} {:8.3}", name, f0 / 1e6);
        for fq in freqs {
            let w = 2.0 * PI * fq;
            let x = w * esl - 1.0 / (w * c);
            row += &format!(" {:10.4}{}", esr.hypot(x), if x < 0.0 { "C" } else { "L" });
        }
        println!("{}", row);
    }
    println!("ohms; C: still capacitive, L: past resonance");
    println!("dissipation factor at 120 Hz and at 1 kHz, tan d = w C ESR:");
    for (name, c, _, esr) in &parts[4..] {
        println!("  {}: {:.2}% and {:.2}%", name, 2.0 * PI * 120.0 * c * esr * 100.0, 2.0 * PI * 1e3 * c * esr * 100.0);
    }
}
