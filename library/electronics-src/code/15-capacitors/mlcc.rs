// How a capacitor's build sets its value. An MLCC with n electrodes is n - 1 thin capacitors in
// parallel, C = eps0 er A (n - 1) / d. Three parts worked out from their layer thickness and
// dielectric constant, with the field each layer sees at rated voltage. Then aluminium oxide, grown
// about 1.4 nm thick for every volt it is formed at, on foil etched to many times its flat area.

fn main() {
    let eps0 = 8.854e-12; // F/m
    let parts: [(&str, f64, i32, f64, f64, f64, f64); 3] = [
        ("100 pF C0G 0402", 100e-12, 30, 10.0, 0.18, 1.0, 50.0),
        ("100 nF X7R 0402", 100e-9, 2500, 3.0, 0.18, 1.0, 16.0),
        ("10 uF X5R 0603", 10e-6, 3500, 1.0, 0.72, 0.7, 6.3),
    ];
    println!("part                  er    d um  layers  stack mm  field at rating");
    for (name, target, er, d, area, metal, volts) in parts {
        let layer = eps0 * er as f64 * area * 1e-6 / (d * 1e-6); // one dielectric layer
        let gaps = (target / layer).ceil() as i32;
        let stack = gaps as f64 * (d + metal) / 1000.0;
        println!("{:<20} {:5}  {:5.1}  {:6}  {:8.3}  {:5.2} V/um", name, er, d, gaps, stack, volts / d);
    }
    let (er, nm) = (9.8, 1.4); // aluminium oxide: dielectric constant, and thickness per formation volt
    println!("aluminium electrolytic foil, oxide formed at V_f:");
    for (formed, gain) in [(10, 100), (35, 80), (100, 40), (450, 20)] {
        let d = formed as f64 * nm * 1e-9;
        let flat = eps0 * er * 1e-4 / d; // F per cm^2 of flat foil
        println!("  V_f {:3} V: oxide {:5.1} nm, {:7.2} nF/cm2 flat, {:6.3} uF/cm2 etched to {}x the area", formed,
                 d * 1e9, flat * 1e9, flat * gain as f64 * 1e6, gain);
    }
}
