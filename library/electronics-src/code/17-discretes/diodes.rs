// Losses in diodes. Conducting, a diode behaves like a fixed drop V0 plus a small resistance r, so it
// loses V0 Iavg + r Irms^2. A PN diode switched off while carrying current first conducts backwards
// until its stored charge Qrr is swept out, roughly trr Irrm / 2, and in a converter that costs about
// Qrr V f. A Schottky diode stores no charge but leaks far more, and its leakage roughly doubles for
// every 10 C, which can run away when the diode is hot and the reverse voltage high.

fn main() {
    let (iavg, duty): (f64, f64) = (2.0, 0.5);
    let irms = iavg / duty.sqrt(); // 4 A pulses for half of each cycle
    println!("2 A average as 4 A pulses at half duty: rms {:.3} A", irms);
    let kinds: [(&str, f64, f64); 4] = [("silicon rectifier  ", 0.75, 0.050), ("ultrafast silicon  ", 0.85, 0.060),
                                        ("Schottky, 45 V     ", 0.35, 0.040), ("SiC Schottky, 650 V", 0.90, 0.150)];
    for (name, v0, r) in kinds {
        println!("  {} V0 {:.2} V, r {:3.0} mOhm: {:.2} W", name, v0, r * 1000.0, v0 * iavg + r * irms * irms);
    }
    let (v, f): (f64, f64) = (48.0, 100e3);
    println!("recovery in a 48 V, 100 kHz converter:");
    let parts: [(&str, f64, f64); 3] = [("ultrafast, 35 ns", 35e-9, 1.6), ("fast, 200 ns    ", 200e-9, 3.0),
                                        ("standard, 2 us  ", 2e-6, 4.0)];
    for (name, trr, irrm) in parts {
        let qrr = trr * irrm / 2.0;
        println!("  {} Qrr {:6.1} nC: {:6.3} W", name, qrr * 1e9, qrr * v * f);
    }
    let (ir25, vr): (f64, f64) = (50e-6, 40.0);
    println!("a 45 V Schottky at 40 V reverse, leaking 50 uA at 25 C:");
    for t in (25..=125).step_by(25) {
        let ir = ir25 * 2f64.powf((t - 25) as f64 / 10.0);
        println!("  {:3} C: {:7.3} mA, {:6.3} W", t, ir * 1e3, ir * vr);
    }
}
