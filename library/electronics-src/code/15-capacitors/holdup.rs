// Capacitors that store energy. A reservoir after a full-wave rectifier sags between peaks by about
// dV = I / (2 f C). Falling from V1 to V2 a capacitor gives up C (V1^2 - V2^2) / 2, which carries a
// constant power P for t = C (V1^2 - V2^2) / (2 P), or a constant current I for t = C (V1 - V2) / I.
// A supercapacitor cell stands only about 2.7 V, so cells are stacked, and its ESR drops I ESR at once.

fn main() {
    let (f, load) = (50.0, 1.0); // mains frequency, Hz; load current, A
    println!("reservoir after a full-wave rectifier, 1 A at 50 Hz:");
    for c in [2200e-6f64, 4700e-6, 10000e-6] {
        println!("  {:6.0} uF: ripple {:.3} V peak to peak", c * 1e6, load / (2.0 * f * c));
    }
    let (power, v1, v2, gap): (f64, f64, f64, f64) = (100.0, 400.0, 300.0, 0.02); // W, V, V, s
    let need = 2.0 * power * gap / (v1 * v1 - v2 * v2);
    println!("to carry {:.0} W through a {:.0} ms gap, falling from {:.0} to {:.0} V: C >= {:.1} uF", power, gap * 1000.0,
             v1, v2, need * 1e6);
    for frac in [0.5f64, 0.7] {
        println!("discharged to {:.0}% of its voltage, a capacitor has given up {:.0}% of its energy", frac * 100.0,
                 (1.0 - frac * frac) * 100.0);
    }
    let (c, v1, v2, amps): (f64, f64, f64, f64) = (0.47, 3.3, 1.8, 1e-6); // F, V, V, A: a clock chip kept running
    let t = c * (v1 - v2) / amps;
    println!("0.47 F from 3.3 to 1.8 V at 1 uA keeps a clock running {:.1} hours ({:.2} days)", t / 3600.0, t / 86400.0);
    let (cell, each, esr, rail): (f64, f64, f64, f64) = (2.7, 10.0, 0.02, 5.0); // V, F, Ohm, V
    let cells = (rail / cell).ceil() as i32;
    println!("a {:.1} V stack needs {} cells of {:.1} V: {:.1} F with {:.0} mOhm", rail, cells, cell, each / cells as f64,
             esr * cells as f64 * 1000.0);
    for amps in [1.0f64, 10.0] {
        let drop = amps * esr * cells as f64;
        let t = each / cells as f64 * (rail - drop - 3.0) / amps;
        println!("  {:4.1} A: {:.2} V lost at once, then {:.2} s before the rail reaches 3.0 V", amps, drop, t);
    }
}
