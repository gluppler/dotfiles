//! Charge, current and energy in a capacitor, parallel plates, and capacitors combined.

/// Permittivity of free space, farads per metre.
const EPS0: f64 = 8.854187817e-12;

/// C = eps0 eps_r A / d.
fn plates(eps_r: f64, area: f64, gap: f64) -> f64 {
    EPS0 * eps_r * area / gap
}

/// In series capacitors combine like resistors in parallel.
fn series(a: f64, b: f64) -> f64 {
    1.0 / (1.0 / a + 1.0 / b)
}

fn main() {
    let (c, v) = (100e-9_f64, 5.0_f64);
    println!("100 nF at {v:.0} V: q = {:.3} uC, W = {:.3} uJ", c * v * 1e6, 0.5 * c * v * v * 1e6);
    for (name, slew) in [("1 V/ms", 1e3), ("1 V/us", 1e6), ("1 V/ns", 1e9)] {
        println!("  changing at {name} takes i = C dv/dt = {:.1} mA", c * slew * 1e3);
    }
    println!("a 1 F supercapacitor at 2.7 V holds {:.3} J", 0.5 * 1.0 * 2.7 * 2.7);
    for (name, eps_r, area, gap) in [
        ("1 cm^2 in air, 1 mm apart", 1.0, 1e-4, 1e-3),
        ("1 cm^2 pad over 1.6 mm FR-4", 4.5, 1e-4, 1.6e-3),
        ("100 cm^2 of planes 0.1 mm apart", 4.3, 1e-2, 0.1e-3),
    ] {
        println!("{name}: {:.2} pF", plates(eps_r, area, gap) * 1e12);
    }
    println!("10 uF in parallel with 100 nF: {:.2} uF", (10e-6 + 100e-9) * 1e6);
    println!(
        "1 uF in series with 1 uF: {:.2} uF; 100 nF in series with 10 nF: {:.2} nF",
        series(1e-6, 1e-6) * 1e6,
        series(100e-9, 10e-9) * 1e9
    );
}
