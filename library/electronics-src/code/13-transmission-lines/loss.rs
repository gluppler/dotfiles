//! Skin depth and the two losses of a 50 ohm microstrip on FR-4.
use std::f64::consts::{LN_10, PI};

const C0: f64 = 299_792_458.0;
const MU0: f64 = 4e-7 * PI; // permeability of free space, H/m
const SIGMA: f64 = 5.8e7; // conductivity of copper, S/m
const DB: f64 = 20.0 / LN_10; // decibels per neper

fn skin_depth(f: f64) -> f64 {
    1.0 / (PI * f * MU0 * SIGMA).sqrt()
}

/// Conductor and dielectric attenuation in dB per metre.
fn microstrip_loss(f: f64, w: f64, z0: f64, er: f64, e_eff: f64, tan_d: f64) -> (f64, f64) {
    let rs = (PI * f * MU0 / SIGMA).sqrt(); // surface resistance, ohm per square
    let alpha_c = rs / (z0 * w);
    let k0 = 2.0 * PI * f / C0;
    let alpha_d = k0 * er * (e_eff - 1.0) * tan_d / (2.0 * e_eff.sqrt() * (er - 1.0));
    (DB * alpha_c, DB * alpha_d)
}

fn main() {
    let (w, z0, er, e_eff, tan_d) = (0.389e-3, 50.2, 4.3, 3.266, 0.02);
    println!("50 ohm microstrip, w 0.389 mm on FR-4 (er 4.3, tan d 0.02):");
    for f in [0.1e9, 1e9, 5e9, 10e9] {
        let (ac, ad) = microstrip_loss(f, w, z0, er, e_eff, tan_d);
        println!(
            "  {:.1} GHz: skin depth {:.2} um, conductor {ac:.2} dB/m, dielectric {ad:.2} dB/m, \
             250 mm loses {:.2} dB",
            f / 1e9,
            skin_depth(f) * 1e6,
            (ac + ad) * 0.25
        );
    }
}
