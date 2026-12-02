//! Small capacitors and inductors on a line: how big a dip, how much delay, and loaded impedance.

/// A capacitor partway along a line: time constant of the dip (also the delay it adds) and the limit.
fn shunt_c(z0: f64, c: f64, rise: f64) -> (f64, f64) {
    (z0 * c / 2.0, 4e-12 * rise / 1e-9) // limit: C in pF below 4 x rise time in ns
}

fn series_l(z0: f64, l: f64, rise: f64) -> (f64, f64) {
    (l / (2.0 * z0), 10e-9 * rise / 1e-9) // limit: L in nH below 10 x rise time in ns
}

/// Equal loads every 'spacing' metres lower the impedance and slow the line.
fn loaded(z0: f64, delay: f64, c_line: f64, c_load: f64, spacing: f64) -> (f64, f64) {
    let ratio = (1.0 + c_load / (c_line * spacing)).sqrt();
    (z0 / ratio, delay * ratio)
}

fn main() {
    let (z0, rise) = (50.0, 0.5e-9);
    let (tau, limit) = shunt_c(z0, 2e-12, rise);
    println!(
        "2 pF partway along a {z0:.0} ohm line, {:.0} ps edge: tau {:.0} ps, delay added {:.0} ps, limit {:.1} pF",
        rise * 1e12,
        tau * 1e12,
        tau * 1e12,
        limit * 1e12
    );
    let (tau, limit) = series_l(z0, 3e-9, rise);
    println!("3 nH in series: tau {:.0} ps, limit {:.1} nH", tau * 1e12, limit * 1e9);
    let (z, d) = loaded(z0, 6.03e-9, 120e-12, 3e-12, 0.025);
    println!(
        "3 pF every 25 mm on a line with 120 pF/m: Z0 falls to {z:.1} ohm, delay rises to {:.2} ns/m",
        d * 1e9
    );
}
