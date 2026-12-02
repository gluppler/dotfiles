// Resistors that measure. A platinum RTD follows the Callendar-Van Dusen equation,
// R = R0 (1 + A T + B T^2), with C (T - 100) T^3 added below 0 C; above 0 C the quadratic solves back
// for T. A strain gauge changes by dR / R = GF e, so little that it sits in a Wheatstone bridge: with
// x = GF e a quarter bridge gives V x / (4 (1 + x / 2)), a half bridge V x / 2 and a full bridge V x.

const R0: f64 = 100.0; // Pt100 to IEC 60751
const A: f64 = 3.9083e-3;
const B: f64 = -5.775e-7;
const C: f64 = -4.183e-12;

// The resistance of a Pt100 at t C.
fn pt(t: f64) -> f64 {
    let mut r = 1.0 + A * t + B * t * t;
    if t < 0.0 {
        r = r + C * (t - 100.0) * t * t * t;
    }
    R0 * r
}

// No minus sign on a value that prints as 0.00.
fn tidy(x: f64) -> f64 {
    if x.abs() < 0.005 { 0.0 } else { x }
}

fn main() {
    let alpha = (pt(100.0) - pt(0.0)) / (100.0 * pt(0.0));
    println!("Pt100: alpha = (R100 - R0) / (100 R0) = {:.6} per C", alpha);
    for t in [-40.0, 0.0, 25.0, 100.0, 200.0, 400.0] {
        let line = R0 * (1.0 + alpha * t);
        println!("  {:6.1} C: {:8.3} ohm; the straight line through 0 and 100 C gives {:8.3} ohm, {:5.2} C out", t, pt(t),
                 line, tidy((line - pt(t)) / (alpha * R0)));
    }
    for r in [110.0, 150.0, 200.0] {
        let t = (-A + (A * A - 4.0 * B * (1.0 - r / R0)).sqrt()) / (2.0 * B);
        println!("  {:.1} ohm is {:.2} C, and {:.2} C gives back {:.3} ohm", r, t, t, pt(t));
    }
    for amps in [1e-3, 5e-3] {
        let watts = amps * amps * pt(0.0);
        println!("  {:.0} mA through it at 0 C: {:.2} mW, reading {:.2} C high in a mount that warms it 0.2 C per mW",
                 amps * 1e3, watts * 1e3, watts * 1e3 * 0.2);
    }
    let (gf, ohms, volts): (f64, f64, f64) = (2.0, 350.0, 5.0);
    println!("strain gauge, {:.0} ohm, gauge factor {:.1}, bridge fed {:.0} V; outputs in mV:", ohms, gf, volts);
    for micro in [100, 500, 1000] {
        let x = gf * micro as f64 * 1e-6;
        let quarter = volts * x / (4.0 * (1.0 + x / 2.0));
        println!("  {:4} microstrain: dR {:.3} ohm; quarter {:.4} ({:.2}% under the straight line), half {:.4}, full {:.4}",
                 micro, ohms * x, quarter * 1e3, (volts * x / 4.0 - quarter) / (volts * x / 4.0) * 100.0,
                 volts * x / 2.0 * 1e3, volts * x * 1e3);
    }
}
