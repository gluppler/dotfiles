// A coil on a magnetic core. The core is a magnetic circuit: a winding of N turns drives a flux
// through the core's reluctance R = l / (mu0 mu_r A), and L = N^2 / R, or L = A_L N^2 with A_L the
// inductance per turn squared. A small air gap adds a large reluctance, so the effective
// permeability falls to mu_r / (1 + mu_r l_g / l_e), and the core takes far more current before the
// flux density B = L I / (N A) reaches saturation. Core loss per volume follows Steinmetz,
// P = k f^alpha B^beta.

fn main() {
    let mu0 = 4e-7 * std::f64::consts::PI;
    let (ae, le, mur, bsat): (f64, f64, f64, f64) = (40e-6, 60e-3, 2400.0, 0.35); // m^2, m, relative permeability, T
    let target = 100e-6f64; // H
    println!("a ferrite core, 40 mm2 across, 60 mm round, mu_r 2400, saturating at 0.35 T:");
    for gap in [0.0f64, 0.2e-3, 0.5e-3, 1.0e-3] {
        let mue = mur / (1.0 + mur * gap / le);
        let al = mu0 * mue * ae / le;
        let turns = (target / al).sqrt().ceil() as i32;
        let n = turns as f64;
        let ell = al * n * n;
        let isat = bsat * n * ae / ell;
        println!("  gap {:.1} mm: mu_e {:7.1}, A_L {:7.1} nH, {:3} turns for {:6.1} uH, saturates at {:6.3} A, stores {:7.1} uJ",
                 gap * 1000.0, mue, al * 1e9, turns, ell * 1e6, isat, ell * isat * isat / 2.0 * 1e6);
    }
    let (k, alpha, beta): (f64, f64, f64) = (1.27e-6, 1.3, 2.6); // illustrative constants: mW/cm3 with f in kHz and B in mT
    println!("core loss, P = k f^alpha B^beta:");
    for (f, b) in [(100, 100), (200, 100), (100, 200), (400, 50)] {
        let loss = k * (f as f64).powf(alpha) * (b as f64).powf(beta);
        println!("  {:3} kHz, {:3} mT peak: {:7.1} mW/cm3, {:.3} W in 2.4 cm3", f, b, loss, loss * 2.4 / 1000.0);
    }
}
