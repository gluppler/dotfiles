// A Zener diode as a shunt regulator, and a TVS diode as a clamp. The series resistor must pass the
// largest load current plus a little for the Zener at the lowest input: R <= (Vin,min - VZ) / (IL + IZ).
// With no load at the highest input all of it goes through the Zener. Its dynamic resistance rz sets how
// well it regulates. A TVS diode clamps at about VBR + Rd I, where Rd comes from the datasheet's
// breakdown and clamping voltages; a surge from a source resistance Rs drives I = (V - VBR) / (Rs + Rd).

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
    let (vmin, vmax, vz, iload, izmin, rz): (f64, f64, f64, f64, f64, f64) = (9.0, 15.0, 5.6, 0.020, 0.005, 10.0);
    let rmax = (vmin - vz) / (iload + izmin);
    let r = below(rmax);
    println!("5.6 V from 9 to 15 V, up to 20 mA: R at most {:.1} ohm, use {:.0} ohm", rmax, r);
    println!("no load at 15 V: Zener {:.3} W, resistor {:.3} W", vz * (vmax - vz) / r, (vmax - vz) * (vmax - vz) / r);
    println!("line regulation, 9 to 15 V with no load: {:.0} mV", (vmax - vmin) * rz / (r + rz) * 1000.0);
    println!("load regulation, 0 to 20 mA: {:.0} mV", iload * rz * r / (r + rz) * 1000.0);
    let (vwm, vbr, vc, ipp): (f64, f64, f64, f64) = (28.0, 31.1, 45.4, 13.2); // a 600 W TVS for a 24 V line, 10/1000 us
    let rd = (vc - vbr) / ipp;
    println!("TVS for a 24 V line: stand-off {:.0} V, breakdown {:.1} V, {:.1} V at {:.1} A: Rd {:.3} ohm", vwm, vbr, vc,
             ipp, rd);
    for (surge, rs) in [(500.0f64, 42.0f64), (1000.0, 42.0), (500.0, 2.0)] {
        let i = (surge - vbr) / (rs + rd);
        println!("  {:4.0} V through {:2.0} ohm: {:6.1} A, clamped at {:6.1} V, {:7.0} W peak", surge, rs, i, vbr + rd * i,
                 (vbr + rd * i) * i);
    }
}
