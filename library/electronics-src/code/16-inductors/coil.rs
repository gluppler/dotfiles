// An air-core coil. Wheeler's formula gives the inductance of a single-layer coil of radius r and
// length l, both in centimetres, wound with N turns: L = 0.394 r^2 N^2 / (9 r + 10 l) microhenries,
// good to about 1 % when l > 0.8 r. Inductance grows as N^2. The energy held is L I^2 / 2, and a
// current can change only as fast as V / L allows, so breaking a current makes a voltage L dI/dt.

fn wheeler(r: f64, length: f64, turns: i32) -> f64 {
    let n = turns as f64;
    0.394 * r * r * n * n / (9.0 * r + 10.0 * length)
}

fn main() {
    println!("single-layer air coils:");
    let coils: [(f64, f64, i32); 5] = [(0.5, 1.0, 10), (0.5, 1.0, 20), (0.5, 2.0, 20), (1.0, 2.0, 20), (2.5, 5.0, 40)];
    for (r, length, turns) in coils {
        println!("  r {:.1} cm, length {:.1} cm, {:2} turns: {:7.3} uH", r, length, turns, wheeler(r, length, turns));
    }
    println!("doubling the turns on the same former: x{:.2}", wheeler(0.5, 1.0, 20) / wheeler(0.5, 1.0, 10));
    let stores: [(&str, f64, f64); 3] = [("relay coil, 0.5 H", 0.5, 0.1), ("buck inductor, 10 uH", 10e-6, 3.0),
                                         ("choke, 10 mH", 10e-3, 1.0)];
    for (name, ell, amps) in stores {
        println!("{} at {:.1} A holds {:8.3} mJ", name, amps, ell * amps * amps / 2.0 * 1000.0);
    }
    let (ell, amps, fall): (f64, f64, f64) = (0.5, 0.1, 1e-6);
    println!("breaking 100 mA in a 0.5 H coil within 1 us would need {:.0} V; a diode across it lets the current fall \
              over {:.1} ms through 60 ohms of winding", ell * amps / fall, ell / 60.0 * 1000.0);
    let (volts, ell): (f64, f64) = (12.0, 10e-6);
    println!("12 V across 10 uH ramps the current at {:.1} A/us: 3 A in {:.2} us", volts / ell / 1e6, 3.0 * ell / volts * 1e6);
}
