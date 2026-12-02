// Controlled impedance: microstrip impedance by IPC-2141, the width for 50 ohms, the effective
// permittivity, how fast a signal travels, and how long a track can be before it must be
// treated as a transmission line.

const ER: f64 = 4.3; // FR-4
const T: f64 = 0.035; // 1 oz copper, mm

fn impedance(w: f64, h: f64) -> f64 {
    87.0 / (ER + 1.41).sqrt() * (5.98 * h / (0.8 * w + T)).ln()
}

fn width_for(ohms: f64, h: f64) -> f64 {
    (5.98 * h * (-ohms * (ER + 1.41).sqrt() / 87.0).exp() - T) / 0.8
}

fn effective(w: f64, h: f64) -> f64 {
    (ER + 1.0) / 2.0 + (ER - 1.0) / 2.0 / (1.0 + 12.0 * h / w).sqrt()
}

fn main() {
    let h = 0.2; // mm of prepreg to the plane below
    for w in [0.1, 0.2, 0.3, 0.38] {
        println!("w {:.2} mm over h {:.1} mm, w/h {:.2}: Z0 = {:6.2} ohm", w, h, w / h, impedance(w, h));
    }
    let w50 = width_for(50.0, h);
    println!("50 ohm needs {:.4} mm; back through the formula: {:.4} ohm", w50, impedance(w50, h));
    println!("on a 1.6 mm two-layer board it needs {:.3} mm", width_for(50.0, 1.6));
    let e = effective(w50, h);
    let speed = 299.792458 / e.sqrt(); // mm per ns
    let inner = 299.792458 / ER.sqrt();
    println!("effective permittivity {:.4}: {:.1} mm/ns on the surface, {:.1} mm/ns inside the board", e, speed, inner);
    println!("100 mm of the 50 ohm track delays a signal {:.4} ns", 100.0 / speed);
    for rise in [5.0, 1.0, 0.5, 0.1] {
        println!("rise time {:3.1} ns: a transmission line beyond {:6.1} mm, a sixth of the rise time", rise, speed * rise / 6.0);
    }
}
