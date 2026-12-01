//! Series and parallel resistors, and voltage and current dividers, with and without a load.

fn series(rs: &[f64]) -> f64 {
    let mut total = 0.0;
    for r in rs {
        total += r;
    }
    total
}

/// In parallel the conductances add.
fn parallel(rs: &[f64]) -> f64 {
    let mut g = 0.0;
    for r in rs {
        g += 1.0 / r;
    }
    1.0 / g
}

/// V_out = V_in R2 / (R1 + R2), with nothing drawing current from the output.
fn divider(vin: f64, r1: f64, r2: f64) -> f64 {
    vin * r2 / (r1 + r2)
}

fn main() {
    let rs = [1000.0, 2200.0, 4700.0];
    println!("1k, 2.2k and 4.7k: {:.0} ohm in series, {:.1} ohm in parallel", series(&rs), parallel(&rs));
    println!(
        "10k in parallel with 1k: {:.1} ohm; two 10k: {:.1} ohm",
        parallel(&[10e3, 1e3]),
        parallel(&[10e3, 10e3])
    );
    println!("5 V on 10k over 4.7k: {:.3} V", divider(5.0, 10e3, 4.7e3));
    for load in [0.0, 1e6, 220e3, 100e3] {
        // A load sits in parallel with the lower resistor.
        let bottom = if load == 0.0 { 100e3 } else { parallel(&[100e3, load]) };
        let name = if load == 0.0 { "no load".to_string() } else { format!("a {:.0}k load", load / 1e3) };
        println!("4.2 V on 100k over 100k with {name}: {:.3} V", divider(4.2, 100e3, bottom));
    }
    let (i, r1, r2) = (3e-3_f64, 1e3_f64, 2e3_f64);
    println!(
        "{:.0} mA into 1k and 2k in parallel: {:.3} mA through 1k, {:.3} mA through 2k",
        i * 1e3,
        i * r2 / (r1 + r2) * 1e3,
        i * r1 / (r1 + r2) * 1e3
    );
}
