//! Ohm's law, the power a resistor turns into heat, and the resistance of a conductor.
use std::f64::consts::PI;

/// Resistivity of copper, ohm metres.
const RHO_COPPER: f64 = 1.68e-8;

/// Current, conductance and power for a voltage across a resistance.
fn ohm(volts: f64, ohms: f64) -> (f64, f64, f64) {
    let amps = volts / ohms;
    (amps, 1.0 / ohms, volts * amps)
}

/// R = rho L / A.
fn conductor(rho: f64, length: f64, area: f64) -> f64 {
    rho * length / area
}

fn main() {
    for (volts, ohms, rating) in [(5.0, 220.0, 0.25), (3.3, 1000.0, 0.125), (12.0, 4.7, 0.25)] {
        let (amps, siemens, watts) = ohm(volts, ohms);
        let verdict = if watts < rating { "fine" } else { "too much" };
        println!(
            "{volts:.1} V across {ohms:.1} ohm: {:.2} mA, G {:.3} mS, {:.1} mW, {verdict} for a {rating:.3} W part",
            amps * 1e3,
            siemens * 1e3,
            watts * 1e3
        );
    }
    let (amps, ohms) = (0.5_f64, 10.0_f64);
    let volts = amps * ohms;
    println!(
        "{amps:.1} A in {ohms:.0} ohm: V I {:.3} W, I^2 R {:.3} W, V^2 / R {:.3} W",
        volts * amps,
        amps * amps * ohms,
        volts * volts / ohms
    );
    let radius = 0.1e-3;
    for (name, length, area) in [
        ("1 m of 0.5 mm^2 wire", 1.0, 0.5e-6),
        ("1 m of 0.2 mm diameter wire", 1.0, PI * radius * radius),
        ("10 cm trace, 0.25 mm wide and 35 um thick", 0.1, 0.25e-3 * 35e-6),
    ] {
        println!("{name}: {:.1} mohm", conductor(RHO_COPPER, length, area) * 1e3);
    }
}
