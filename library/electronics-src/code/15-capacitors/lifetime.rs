// How long an electrolytic capacitor lasts. A wet aluminium part's life doubles for every 10 C
// cooler its core runs than its rating, L = L0 2^((T0 - T) / 10); a polymer part's grows tenfold for
// every 20 C. Ripple current heats the core by I^2 ESR times the can's thermal resistance. Leakage
// after a few minutes is specified as about 0.01 C V microamps, or 3 uA if that is more.

fn main() {
    let (l0, t0): (f64, f64) = (2000.0, 105.0); // rated life in hours at the rated temperature, C
    let year = 8766.0; // hours
    println!("2000 h at 105 C, wet aluminium against polymer:");
    for t in [105.0, 85.0, 65.0, 45.0] {
        let wet = l0 * 2f64.powf((t0 - t) / 10.0);
        let polymer = l0 * 10f64.powf((t0 - t) / 20.0);
        println!("  core at {:5.1} C: wet {:9.0} h ({:5.1} years), polymer {:10.0} h ({:6.1} years)", t, wet, wet / year,
                 polymer, polymer / year);
    }
    let (esr, theta, ambient) = (0.1, 40.0, 65.0); // ohm, C per W from core to air, C
    for amps in [0.5f64, 1.0, 1.5] {
        let rise = amps * amps * esr * theta;
        let life = l0 * 2f64.powf((t0 - ambient - rise) / 10.0);
        println!("{:.1} A rms of ripple: core {:5.2} C above {:.0} C air, wet life {:7.0} h ({:.1} years)", amps, rise,
                 ambient, life, life / year);
    }
    for (c, v) in [(470.0f64, 25.0f64), (100.0, 16.0), (10.0, 16.0)] {
        let leak = (0.01 * c * v).max(3.0);
        println!("{:5.0} uF {:2.0} V: leakage up to {:6.1} uA after a few minutes at rated voltage", c, v, leak);
    }
}
