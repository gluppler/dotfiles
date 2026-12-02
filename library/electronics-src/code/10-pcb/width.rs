// Track width for a current by IPC-2221, I = k dT^0.44 A^0.725: the equation turned round for
// the cross-section, divided by the copper thickness; then the current each common width carries.

/// mm of track for `current` amps at a rise of `rise` degrees.
fn width(current: f64, rise: f64, k: f64, ounces: f64) -> f64 {
    let area = (current / (k * rise.powf(0.44))).powf(1.0 / 0.725); // square mils
    area / (1.378 * ounces) * 0.0254 // 1 oz copper is 1.378 mil thick
}

fn carries(mm: f64, rise: f64, k: f64, ounces: f64) -> f64 {
    let area = mm / 0.0254 * 1.378 * ounces;
    k * rise.powf(0.44) * area.powf(0.725)
}

fn main() {
    println!("current  outer 10 C  outer 20 C  inner 10 C  outer 10 C, 2 oz");
    for i in [0.25, 0.5, 1.0, 2.0, 3.0, 5.0] {
        println!(
            "{:5.2} A  {:7.2} mm  {:7.2} mm  {:7.2} mm  {:9.2} mm",
            i,
            width(i, 10.0, 0.048, 1.0),
            width(i, 20.0, 0.048, 1.0),
            width(i, 10.0, 0.024, 1.0),
            width(i, 10.0, 0.048, 2.0)
        );
    }
    for mm in [0.15, 0.25, 0.5, 1.0, 2.0] {
        println!(
            "a {:.2} mm outer track carries {:.2} A for 10 C, {:.2} A for 20 C",
            mm,
            carries(mm, 10.0, 0.048, 1.0),
            carries(mm, 20.0, 0.048, 1.0)
        );
    }
    println!(
        "doubling the width multiplies the current by 2^0.725 = {:.3}, not 2: a wide track cools less well for its size",
        2f64.powf(0.725)
    );
}
