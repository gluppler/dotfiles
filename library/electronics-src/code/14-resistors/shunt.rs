// A current-sense resistor: R = V_full / I_full, and the power it takes, I^2 R. The solder and copper
// at each end add resistance that only a four-terminal (Kelvin) connection leaves out; the element's
// tempco and the thermocouple voltage where it meets the copper set the rest of the error.

fn main() {
    let (full, drop): (f64, f64) = (10.0, 0.05); // A at full scale, and the drop wanted then, V
    let r = drop / full;
    let p = full * full * r;
    println!("{:.0} mV at {:.0} A: R = {:.1} mohm, taking {:.2} W at full scale, {:.0}% of a 2 W part", drop * 1e3, full,
             r * 1e3, p, p / 2.0 * 100.0);
    let pad = 0.25e-3; // ohm of solder and copper at each end, inside the current path
    let two = r + 2.0 * pad;
    println!("measured at the current pads: {:.2} mohm, {:.1}% high; at separate sense pads: {:.2} mohm", two * 1e3,
             (two - r) / r * 100.0, r * 1e3);
    for rise in [10, 40] {
        for (name, ppm) in [("manganin element, 50 ppm/C", 50.0), ("copper track, 3930 ppm/C", 3930.0)] {
            println!("{} C warmer, {}: reads {:.2}% high", rise, name, ppm * 1e-6 * rise as f64 * 100.0);
        }
    }
    let emf = 1e-6 * 3.0; // manganin against copper: about 1 uV per C, with the ends 3 C apart
    for amps in [10.0, 1.0, 0.1, 0.01] {
        let v = amps * r;
        println!("{:6.2} A: {:8.1} uV across it, and 3 uV of thermocouple voltage is {:.3}% of that", amps, v * 1e6,
                 emf / v * 100.0);
    }
}
