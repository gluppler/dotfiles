// Thermal noise, v = sqrt(4 k T R B), the same for every resistor of one value whatever it is made
// of; and current noise, which flows only while a direct voltage is across the part and is rated as a
// noise index in dB: microvolts of noise per volt of DC, in each decade of frequency.

fn main() {
    let (k, t): (f64, f64) = (1.380649e-23, 300.0); // Boltzmann's constant, J/K; and room temperature, K
    println!("thermal noise at 300 K, as a voltage in series or a current in parallel:");
    let resistances: [f64; 5] = [50.0, 1e3, 10e3, 100e3, 1e6];
    for r in resistances {
        let density = (4.0 * k * t * r).sqrt();
        println!("  {:9.0} ohm: {:7.3} nV/rtHz, {:7.3} pA/rtHz, {:7.3} uV rms over 20 kHz", r, density * 1e9,
                 (4.0 * k * t / r).sqrt() * 1e12, density * 20e3f64.sqrt() * 1e6);
    }
    let (volts, r, f1, f2): (f64, f64, f64, f64) = (10.0, 100e3, 10.0, 10e3);
    let decades = (f2 / f1).log10();
    let thermal = (4.0 * k * t * r * (f2 - f1)).sqrt();
    println!("100 kohm with {:.0} V across it, {:.0} Hz to {:.0} Hz, {:.0} decades: thermal noise {:.3} uV rms", volts,
             f1, f2, decades, thermal * 1e6);
    let kinds: [(&str, f64); 3] = [("thick film", -10.0), ("thin film", -30.0), ("metal foil", -40.0)];
    for (kind, index) in kinds {
        let per = 10f64.powf(index / 20.0); // uV of noise per V of DC, per decade
        let excess = per * 1e-6 * volts * decades.sqrt();
        let total = (thermal * thermal + excess * excess).sqrt();
        println!("  {:<10}, index {:.0} dB = {:.4} uV/V: current noise {:.3} uV, total {:.3} uV rms", kind, index, per,
                 excess * 1e6, total * 1e6);
    }
}
