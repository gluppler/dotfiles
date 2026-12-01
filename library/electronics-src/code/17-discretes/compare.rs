// Which switch for 400 V? A MOSFET in conduction is a resistance, so its drop grows with current, and a
// high-voltage silicon MOSFET's resistance is large and doubles or more when hot. An IGBT behaves like a
// fixed drop and a small resistance, V0 + r I, as a diode does. Below the current I = V0 / (R - r) the
// MOSFET loses less; above it, the IGBT. A silicon carbide MOSFET moves that crossing far up.

fn main() {
    let (v0, r): (f64, f64) = (0.8, 0.032); // 650 V IGBT, hot
    let (si, sic): (f64, f64) = (0.099 * 2.2, 0.045 * 1.4); // 650 V MOSFETs, 25 C resistance times their rise at 125 C
    println!("hot resistances: silicon superjunction {:.0} mOhm, silicon carbide {:.0} mOhm; IGBT {:.1} V + {:.0} mOhm",
             si * 1000.0, sic * 1000.0, v0, r * 1000.0);
    println!("the IGBT drops less above {:.1} A against silicon, {:.1} A against SiC", v0 / (si - r), v0 / (sic - r));
    println!("    A    drop: Si     SiC   IGBT     loss: Si     SiC    IGBT   least");
    for amps in [3.0f64, 6.0, 12.0, 24.0, 50.0] {
        let (ds, dc, di) = (amps * si, amps * sic, v0 + r * amps);
        let least = if ds <= dc && ds <= di { "Si" } else if dc <= di { "SiC" } else { "IGBT" };
        println!("{:5.0} {:12.2} {:7.2} {:6.2} {:13.1} {:7.1} {:7.1}   {}", amps, ds, dc, di, amps * ds, amps * dc, amps * di,
                 least);
    }
}
