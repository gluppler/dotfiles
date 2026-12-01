//! Characteristic impedance from the shape of the conductors.
use std::f64::consts::PI;

const C0: f64 = 299_792_458.0; // speed of light in vacuum, m/s
const ETA0: f64 = 376.730_313_668; // impedance of free space, ohm

/// Effective permittivity and Z0 of a thin microstrip (Hammerstad and Wheeler).
fn microstrip(w: f64, h: f64, er: f64) -> (f64, f64) {
    let u = w / h;
    let e_eff = (er + 1.0) / 2.0 + (er - 1.0) / 2.0 / (1.0 + 12.0 / u).sqrt();
    let z0 = if u <= 1.0 {
        60.0 / e_eff.sqrt() * (8.0 / u + u / 4.0).ln()
    } else {
        120.0 * PI / (e_eff.sqrt() * (u + 1.393 + 0.667 * (u + 1.444).ln()))
    };
    (e_eff, z0)
}

/// Strip width for a wanted Z0: the inverse of the formulas above.
fn microstrip_width(z0: f64, h: f64, er: f64) -> f64 {
    let a = z0 / 60.0 * ((er + 1.0) / 2.0).sqrt() + (er - 1.0) / (er + 1.0) * (0.23 + 0.11 / er);
    let b = 377.0 * PI / (2.0 * z0 * er.sqrt());
    let mut u = 8.0 * a.exp() / ((2.0 * a).exp() - 2.0);
    if u > 2.0 {
        u = 2.0 / PI
            * (b - 1.0 - (2.0 * b - 1.0).ln()
                + (er - 1.0) / (2.0 * er) * ((b - 1.0).ln() + 0.39 - 0.61 / er));
    }
    u * h
}

/// The IPC-2141 approximation, which includes the copper thickness t.
fn ipc_microstrip(w: f64, h: f64, t: f64, er: f64) -> f64 {
    87.0 / (er + 1.41).sqrt() * (5.98 * h / (0.8 * w + t)).ln()
}

/// Width of a thin strip centred between planes b apart, for a wanted Z0.
fn stripline_width(z0: f64, b: f64, er: f64) -> f64 {
    let x = 30.0 * PI / (er.sqrt() * z0) - 0.441;
    if er.sqrt() * z0 < 120.0 {
        x * b
    } else {
        (0.85 - (0.6 - x).sqrt()) * b
    }
}

fn coax(d_outer: f64, d_inner: f64, er: f64) -> f64 {
    ETA0 / (2.0 * PI * er.sqrt()) * (d_outer / d_inner).ln()
}

fn main() {
    let (er, h) = (4.3, 0.2e-3);
    let w = microstrip_width(50.0, h, er);
    let (e_eff, z0) = microstrip(w, h, er);
    let v = C0 / e_eff.sqrt();
    println!("microstrip on FR-4 (er {er:.1}, h {:.2} mm): 50 ohm needs w = {:.3} mm", h * 1e3, w * 1e3);
    println!(
        "  check: er_eff {e_eff:.3}, Z0 {z0:.1} ohm; IPC-2141 with 35 um copper gives {:.1} ohm",
        ipc_microstrip(w, h, 35e-6, er)
    );
    println!(
        "  per metre: L {:.1} nH, C {:.1} pF, delay {:.2} ns",
        z0 / v * 1e9,
        1.0 / (z0 * v) * 1e12,
        1.0 / v * 1e9
    );
    println!(
        "stripline (er {er:.1}, planes 0.50 mm apart): 50 ohm needs w = {:.3} mm",
        stripline_width(50.0, 0.5e-3, er) * 1e3
    );
    println!("coax (er 2.25, d 0.90 mm, D 2.95 mm): Z0 {:.1} ohm", coax(2.95, 0.90, 2.25));
}
