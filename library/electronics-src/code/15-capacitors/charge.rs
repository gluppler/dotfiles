// What a capacitor holds. Plates of area A a distance d apart, with a dielectric of relative
// permittivity er between them, make C = eps0 er A / d. The charge is Q = C V and the energy C V^2 / 2,
// and a current I = C dV/dt flows only while the voltage changes. In parallel capacitances add; in
// series their reciprocals add, and the smallest takes the largest share of the voltage.

fn main() {
    let eps0 = 8.854e-12; // F/m
    let plates: [(&str, f64, f64, f64); 3] = [
        ("1 cm2 in air, 1 mm apart", 1.0, 1.0, 1.0),
        ("1 cm2 of polypropylene film, 10 um thick", 2.2, 1.0, 0.01),
        ("10 x 10 cm of board planes, 0.1 mm of FR-4", 4.3, 100.0, 0.1),
    ];
    println!("parallel plates:");
    for (name, er, area, gap) in plates {
        let c = eps0 * er * area * 1e-4 / (gap * 1e-3); // area in cm^2, gap in mm
        println!("  {}: {:.2} pF", name, c * 1e12);
    }
    println!("charge and energy:");
    let stores: [(&str, f64, f64); 4] = [("100 uF", 100e-6, 12.0), ("10 uF", 10e-6, 400.0), ("4700 uF", 4700e-6, 50.0),
                                         ("1 F", 1.0, 2.7)];
    for (name, c, v) in stores {
        println!("  {:<7} at {:5.1} V: Q {:8.1} mC, E {:7.4} J", name, v, c * v * 1e3, c * v * v / 2.0);
    }
    println!("1 nF swung through 3.3 V in 2 ns draws {:.2} A while it swings", 1e-9 * 3.3 / 2e-9);
    println!("1 mA into 1 uF ramps it at {:.1} V/ms", 1e-3 / 1e-6 / 1000.0);
    let (a, b): (f64, f64) = (10e-6, 22e-6);
    println!("10 uF and 22 uF: {:.3} uF in parallel, {:.3} uF in series", (a + b) * 1e6, a * b / (a + b) * 1e6);
    let total = 12.0;
    println!("in series across {:.0} V the 10 uF takes {:.3} V and the 22 uF {:.3} V", total, total * b / (a + b),
             total * a / (a + b));
}
