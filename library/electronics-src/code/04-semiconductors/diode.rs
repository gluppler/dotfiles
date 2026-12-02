//! The diode equation, an LED's series resistor, and a rectifier's ripple.

const BOLTZMANN: f64 = 1.380649e-23;
const CHARGE: f64 = 1.602176634e-19;
/// Standard resistor values in each decade.
const E12: [u32; 12] = [10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82];

/// V_T = k T / q.
fn thermal_voltage(celsius: f64) -> f64 {
    BOLTZMANN * (celsius + 273.15) / CHARGE
}

/// I = I_S (e^(V / (n V_T)) - 1).
fn diode_current(v: f64, i_s: f64, n: f64, vt: f64) -> f64 {
    i_s * ((v / (n * vt)).exp() - 1.0)
}

/// The diode equation solved for V.
fn diode_voltage(i: f64, i_s: f64, n: f64, vt: f64) -> f64 {
    n * vt * (i / i_s + 1.0).ln()
}

/// The smallest E12 value at least r, so the current comes out no larger than asked.
fn standard_above(r: f64) -> f64 {
    let mut decade = 1.0;
    while decade * 10.0 <= r {
        decade *= 10.0;
    }
    for e in E12 {
        if e as f64 * decade / 10.0 >= r {
            return e as f64 * decade / 10.0;
        }
    }
    10.0 * decade
}

fn main() {
    let vt = thermal_voltage(25.0);
    println!("V_T: {:.2} mV at 25 C, {:.2} mV at 85 C", vt * 1e3, thermal_voltage(85.0) * 1e3);
    let (i_s, n) = (2.52e-9, 1.752); // a small-signal silicon diode
    for v in [0.4, 0.5, 0.6, 0.7] {
        println!("  {v:.1} V forward: {:9.4} mA", diode_current(v, i_s, n, vt) * 1e3);
    }
    for i in [0.1e-3, 1e-3, 10e-3] {
        println!("  {:4.1} mA needs {:.4} V", i * 1e3, diode_voltage(i, i_s, n, vt));
    }
    println!("  each tenfold current adds n V_T ln 10 = {:.1} mV", n * vt * 10.0_f64.ln() * 1e3);
    for (supply, vf, amps) in [(5.0_f64, 2.0_f64, 10e-3_f64), (3.3, 2.0, 5e-3), (3.3, 3.0, 10e-3)] {
        let r = (supply - vf) / amps;
        let std = standard_above(r);
        println!(
            "LED at {vf:.1} V from {supply:.1} V for {:.0} mA: {r:.0} ohm, use {std:.0} ohm for {:.2} mA, {:.1} mW in it",
            amps * 1e3,
            (supply - vf) / std * 1e3,
            (supply - vf) * (supply - vf) / std * 1e3
        );
    }
    for c in [2200e-6, 4700e-6, 10000e-6_f64] {
        println!("full-wave at 50 Hz, 1 A load, {:.0} uF: ripple {:.2} V", c * 1e6, 1.0 / (2.0 * 50.0 * c));
    }
    println!("for 1 V of ripple at 0.5 A and 60 Hz: C = {:.0} uF", 0.5 / (2.0 * 60.0 * 1.0) * 1e6);
}
