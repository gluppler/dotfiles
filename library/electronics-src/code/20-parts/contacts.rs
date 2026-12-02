// Switch and relay contacts. A contact's resistance, tens of milliohms, warms it as I^2 R, and grows as the
// contact wears. Opening a contact on an inductive load draws an arc, because the coil drives its current on
// across the gap. A capacitor across the contact takes the current instead; to hold the voltage below V it must
// store the coil's energy, C >= L I^2 / V^2. A resistor in series with it limits the current when the contact
// next closes on the charged capacitor, R >= Vsupply / Iclose, but makes a step of I R when the contact opens, so
// R <= V / I. Lamps and motors draw several times their running current when switched on, so a contact's rating
// must cover the surge.
fn main() {
    println!("  current A   30 mohm, mW   100 mohm when worn, mW");
    for i in [0.1, 1.0, 5.0, 10.0] {
        println!("{:11.1}{:14.1}{:24.1}", i, i * i * 0.03 * 1000.0, i * i * 0.1 * 1000.0);
    }
    let vmax: f64 = 300.0;
    println!("an RC across the contact, keeping it below {:.0} V and the closing current below 1 A", vmax);
    println!("  load                  V     A   L mH   C at least uF   R from   R to, ohm");
    let loads: [(&str, f64, f64, f64); 3] = [("solenoid valve", 24.0, 0.5, 50.0), ("contactor coil", 24.0, 0.2, 300.0),
                                             ("motor brake", 48.0, 1.0, 100.0)];
    for (name, v, i, mh) in loads {
        let c = mh / 1000.0 * i * i / (vmax * vmax);
        println!("  {:<18}{:4.0}{:6.1}{:7.0}{:16.3}{:9.0}{:11.0}", name, v, i, mh, c * 1e6, v / 1.0, vmax / i);
    }
    println!("  load, 2 A running   surge   surge A   on a 10 A resistive contact");
    for (name, k) in [("heater", 1), ("motor", 6), ("tungsten lamp", 10)] {
        let surge = 2.0 * k as f64;
        println!("  {:<20}{:4}x{:10.0}   {}", name, k, surge, if surge <= 10.0 { "within rating" } else { "beyond rating" });
    }
}
