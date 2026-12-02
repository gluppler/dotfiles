// Electrostatic discharge. A charged person is modelled as a capacitor discharging through a resistor: the
// human body model used to rate chips is 100 pF and 1.5 kohm; the IEC 61000-4-2 test that products must pass is
// 150 pF and 330 ohm, with a faster edge whose first peak the standard sets at 3.75 A per kV. A TVS diode across
// the line conducts above its breakdown voltage and holds the line near Vc = Vbr + I Rdyn, and a resistor between
// it and the chip limits the current into the pin's own small clamp diodes. The TVS's capacitance loads the signal:
// on a 50 ohm line it sees 25 ohm, source and load in parallel, and the edge rolls off at 1 / (2 pi 25 C).
use std::f64::consts::PI;

fn main() {
    println!("  kV   HBM peak A   HBM mJ   IEC V/R A   IEC first peak A   IEC mJ");
    for kv in [2, 4, 8, 15] {
        let v = kv as f64 * 1000.0;
        println!("{:4}{:13.3}{:9.3}{:12.2}{:19.2}{:9.3}", kv, v / 1500.0, 0.5 * 100e-12 * v * v * 1000.0, v / 330.0,
                 3.75 * kv as f64, 0.5 * 150e-12 * v * v * 1000.0);
    }
    let (vbr, rdyn): (f64, f64) = (6.0, 0.4);
    println!("a TVS breaking down at {:.1} V with {:.1} ohm, before a 3.3 V chip whose pin clamps at 3.9 V", vbr, rdyn);
    println!("  kV   current A   clamp V   pin mA through 22, 47, 100 and 220 ohm");
    for kv in [2, 4, 8, 15] {
        let i = 3.75 * kv as f64;
        let vc = vbr + i * rdyn;
        let mut line = format!("{:4}{:12.2}{:10.2}", kv, i, vc);
        for r in [22, 47, 100, 220] {
            line += &format!("{:8.0}", (vc - 3.9) / r as f64 * 1000.0);
        }
        println!("{}", line);
    }
    println!("  series ohm   corner with a 5 pF pin, MHz");
    for r in [22, 47, 100, 220] {
        println!("{:12}{:12.0}", r, 1.0 / (2.0 * PI * r as f64 * 5e-12) / 1e6);
    }
    println!("  TVS pF   corner on a 50 ohm line, MHz");
    for c in [0.2, 0.5, 1.0, 5.0, 30.0] {
        println!("{:8.1}{:10.0}", c, 1.0 / (2.0 * PI * 25.0 * c * 1e-12) / 1e6);
    }
}
