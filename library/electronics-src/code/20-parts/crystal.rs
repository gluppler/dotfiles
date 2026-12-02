// A quartz crystal is a mechanical resonator. Electrically it is a series branch, motional inductance Lm,
// capacitance Cm and resistance ESR, beside the holder's capacitance C0. A Pierce oscillator loads it with two
// capacitors in series and the board's stray capacitance, CL = C1 C2 / (C1 + C2) + Cstray, and the crystal runs
// where it resonates with that load, a little above its series resonance: f = fs (1 + Cm / (2 (C0 + CL))). The
// maker calibrates the frequency at one load, and any other load pulls it. The amplifier must overcome the ESR:
// its transconductance must exceed gm_crit = 4 ESR (2 pi f)^2 (C0 + CL)^2, by five times as the usual rule. The
// power lost in the ESR, the drive level, must stay within the crystal's rating; here the crystal sees 1 V peak.
use std::f64::consts::PI;

fn main() {
    let e12: [f64; 13] = [4.7, 5.6, 6.8, 8.2, 10.0, 12.0, 15.0, 18.0, 22.0, 27.0, 33.0, 39.0, 47.0];
    let stray: f64 = 4.5;
    println!("Pierce oscillator, stray {:.1} pF: C1 = C2 = 2 (CL - Cstray), then the nearest E12 value", stray);
    println!("  crystal            CL pF  C1=C2 pF  E12 pF  CL got  error ppm  gm_crit uA/V  drive uW");
    let crystals: [(&str, f64, f64, f64, f64, f64); 5] = [
        ("32.768 kHz fork", 32768.0, 12.5, 1.3, 0.0025, 70000.0),
        ("8 MHz HC-49/S", 8e6, 20.0, 5.0, 0.015, 80.0),
        ("16 MHz 3.2x2.5", 16e6, 18.0, 3.0, 0.005, 40.0),
        ("25 MHz 2.5x2.0", 25e6, 9.0, 2.0, 0.004, 50.0),
        ("40 MHz 2.0x1.6", 40e6, 8.0, 1.5, 0.004, 60.0),
    ];
    for (name, f, cl, c0, cm, esr) in crystals {
        let exact = 2.0 * (cl - stray);
        let mut best = e12[0];
        for c in e12 {
            if (c - exact).abs() < (best - exact).abs() {
                best = c;
            }
        }
        let got = best / 2.0 + stray;
        let error = cm / 2.0 * (1.0 / (c0 + got) - 1.0 / (c0 + cl)) * 1e6;
        let w = 2.0 * PI * f;
        let load = (c0 + cl) * 1e-12;
        let gm = 4.0 * esr * w * w * load * load * 1e6;
        let irms = w * load / 2f64.sqrt();
        println!("  {:<17}{:6.1}{:10.1}{:8.1}{:8.2}{:11.2}{:14.2}{:10.2}", name, cl, exact, best, got, error, gm,
                 irms * irms * esr * 1e6);
    }
    println!("the 16 MHz crystal, calibrated at 18 pF, under other loads");
    println!("  load pF   offset ppm   offset Hz");
    for load in [10.0, 14.0, 18.0, 22.0, 26.0] {
        let ppm: f64 = 0.005 / 2.0 * (1.0 / (3.0 + load) - 1.0 / (3.0 + 18.0)) * 1e6;
        println!("{:9.1}{:13.2}{:12.1}", load, ppm, ppm * 16.0);
    }
    println!("pulling at 18 pF: {:.2} ppm per pF", 0.005 / (2.0 * 21.0 * 21.0) * 1e6);
    let w = 2.0 * PI * 16e6;
    let gm = 4.0 * 40.0 * w * w * 21e-12 * 21e-12;
    for amp in [1.5e-3, 5e-3, 12e-3] {
        let margin: f64 = amp / gm;
        println!("an amplifier of {:.1} mA/V gives the 16 MHz crystal a margin of {:.2}: {}", amp * 1000.0, margin,
                 if margin >= 5.0 { "enough" } else { "too little" });
    }
}
