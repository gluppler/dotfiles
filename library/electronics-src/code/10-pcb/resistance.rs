// Track resistance by counting squares: R = R_s L / w with R_s = rho / t, the voltage it drops
// and the power it wastes, and how much it rises as the copper warms.

fn main() {
    let (rho, alpha): (f64, f64) = (1.72e-8, 0.00393); // copper: ohm m, and the rise per degree
    for ounces in 1..=2 {
        let t = 35e-6 * ounces as f64;
        println!("{} oz copper, {:.0} um: R_s = rho / t = {:.3} mohm per square", ounces, t * 1e6, rho / t * 1000.0);
    }
    let sheet = rho / 35e-6;
    let tracks: [(f64, i32); 5] = [(0.15, 30), (0.25, 100), (0.5, 100), (1.0, 100), (3.0, 50)];
    for (w, length) in tracks {
        let squares = length as f64 / w;
        let r = sheet * squares;
        println!(
            "{:4.2} mm by {:3} mm: {:4.0} squares, {:6.1} mohm; at 1 A it drops {:.3} V and turns {:6.1} mW to heat",
            w,
            length,
            squares,
            r * 1000.0,
            r,
            r * 1000.0
        );
    }
    let r = sheet * 100.0 / 0.25;
    for rise in [10, 20, 40] {
        println!(
            "the 0.25 mm track {:2} C warmer: {:.1} mohm, {:.1}% more",
            rise,
            r * (1.0 + alpha * rise as f64) * 1000.0,
            alpha * rise as f64 * 100.0
        );
    }
}
