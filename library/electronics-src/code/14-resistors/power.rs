// Power, derating and the voltage limit for thick-film chip resistors. Full power is allowed up to
// 70 C around the part, falling in a straight line to nothing at 155 C. Above the critical
// resistance V^2 / P the working-voltage limit is reached before the power limit. Then five loads at
// 85 C, each given the smallest size that runs it at no more than half its derated power.

const SIZES: [(&str, f64, i32); 5] =
    [("0402", 0.0625, 50), ("0603", 0.1, 75), ("0805", 0.125, 150), ("1206", 0.25, 200), ("2512", 1.0, 200)];
const KNEE: f64 = 70.0; // C: full power up to here
const ZERO: f64 = 155.0; // and none from here

// The fraction of rated power allowed at ambient temperature t.
fn derate(t: f64) -> f64 {
    if t <= KNEE {
        1.0
    } else if t >= ZERO {
        0.0
    } else {
        (ZERO - t) / (ZERO - KNEE)
    }
}

fn main() {
    println!("size  rated W  max V  critical R   allowed W at 85 C, 125 C");
    for (name, rated, vmax) in SIZES {
        let v = vmax as f64;
        println!("{}  {:7.4}  {:5}  {:6.2} kohm   {:7.4}, {:7.4}", name, rated, vmax, v * v / rated / 1e3,
                 rated * derate(85.0), rated * derate(125.0));
    }
    let ambient = 85.0;
    let loads: [(f64, f64); 6] = [(3.3, 10e3), (5.0, 330.0), (12.0, 1e3), (24.0, 2.2e3), (100.0, 220e3), (400.0, 10e6)];
    for (volts, ohms) in loads {
        let watts = volts * volts / ohms;
        let choice = SIZES.iter().find(|(_, rated, vmax)| watts <= 0.5 * rated * derate(ambient) && volts <= *vmax as f64);
        match choice {
            Some((name, rated, vmax)) => println!("{:5.1} V across {:10.1} ohm: {:.4} W -> {}, allowed {:.4} W and {} V",
                                                  volts, ohms, watts, name, rated * derate(ambient), vmax),
            None => println!("{:5.1} V across {:10.1} ohm: {:.4} W, but {:.0} V is over every size's limit: use several \
                              in series or a high-voltage part", volts, ohms, watts, volts),
        }
    }
}
