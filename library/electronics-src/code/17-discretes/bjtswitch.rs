// Bipolar transistors as switches. To saturate, a transistor needs a base current well above IC / hFE:
// a forced gain IC / IB of 10 to 20 for an ordinary transistor, about 250 for a Darlington. A Darlington's
// gain is about the product of its two transistors' gains, b1 b2 + b1 + b2, but it cannot saturate below
// one VBE plus the first transistor's saturation voltage, so it runs hotter.

const E24: [f64; 24] = [1.0, 1.1, 1.2, 1.3, 1.5, 1.6, 1.8, 2.0, 2.2, 2.4, 2.7, 3.0, 3.3, 3.6, 3.9, 4.3, 4.7, 5.1, 5.6, 6.2,
                          6.8, 7.5, 8.2, 9.1];

/// The largest E24 value not above x.
fn below(x: f64) -> f64 {
    let (mut d, mut best) = (1.0, 0.0);
    while d * 10.0 <= x {
        d *= 10.0;
    }
    for v in E24 {
        if v * d <= x {
            best = v * d;
        }
    }
    best
}

fn main() {
    let (vgpio, vbe): (f64, f64) = (3.3, 0.75);
    let coil = 12.0 / 400.0;
    let ib = coil / 10.0;
    let rb = below((vgpio - vbe) / ib);
    println!("relay coil, 12 V and 400 ohm: {:.0} mA; a forced gain of 10 wants {:.1} mA of base current", coil * 1000.0,
             ib * 1000.0);
    println!("  base resistor from 3.3 V: at most {:.0} ohm, use {:.0}: {:.2} mA", (vgpio - vbe) / ib, rb,
             (vgpio - vbe) / rb * 1000.0);
    let amps = 2.0f64;
    println!("a 2 A solenoid:");
    for (name, gain, vsat) in [("single transistor", 10.0f64, 0.5f64), ("Darlington       ", 250.0, 1.1)] {
        println!("  {}: base current {:5.1} mA, saturation {:.1} V, {:.1} W", name, amps / gain * 1000.0, vsat, vsat * amps);
    }
    println!("  25 mOhm MOSFET   : no gate current once switched, {:.2} W", amps * amps * 0.025);
    let (b1, b2): (f64, f64) = (50.0, 30.0);
    println!("a Darlington of gains {:.0} and {:.0}: {:.0} in all", b1, b2, b1 * b2 + b1 + b2);
}
