// Heat in power semiconductors. Heat flows from the junction through the case and a heatsink to the
// air, and each step has a thermal resistance in degrees per watt; in series they add, as resistors do:
// TJ = TA + P (thJC + thCS + thSA). A datasheet's maximum power assumes the case held at 25 C; at a case
// temperature TC the part may dissipate only (TJmax - TC) / thJC. Small packages shed their heat through
// the board's copper and are rated junction to ambient, for a stated area of copper.

fn main() {
    let (vin, vout, amps): (f64, f64, f64) = (12.0, 5.0, 1.5); // a linear regulator
    let (ta, tj): (f64, f64) = (40.0, 110.0); // the hottest air, and the junction temperature aimed for
    let p = (vin - vout) * amps;
    let total = (tj - ta) / p;
    println!("linear regulator, 12 V to 5 V at 1.5 A: {:.1} W to get rid of", p);
    println!("for the junction to stay at {:.0} C in {:.0} C air: {:.2} C/W in all", tj, ta, total);
    let jc = 1.5; // junction to case, C/W
    for (name, cs) in [("bare tab, thin grease  ", 0.2), ("mica washer and grease ", 0.5), ("insulating silicone pad", 1.5)] {
        println!("  {}: heatsink at most {:.2} C/W", name, total - jc - cs);
    }
    let (tjmax, jc): (f64, f64) = (175.0, 1.0);
    println!("a part rated 150 W with its case at 25 C, junction limit 175 C:");
    for tc in [25.0f64, 75.0, 100.0, 125.0, 150.0] {
        println!("  case at {:3.0} C: {:5.1} W", tc, (tjmax - tc) / jc);
    }
    let (power, air, limit): (f64, f64, f64) = (0.8, 50.0, 150.0);
    println!("0.8 W in 50 C air, typical junction-to-ambient figures on a small board:");
    let packs: [(&str, f64); 5] = [("SOT-23            ", 300.0), ("SOT-223           ", 70.0), ("DPAK              ", 55.0),
                                   ("D2PAK             ", 40.0), ("TO-220 in free air", 62.0)];
    for (name, ja) in packs {
        let t = air + power * ja;
        println!("  {} {:4.0} C/W: junction {:4.0} C, {}", name, ja, t, if t <= limit { "fine" } else { "too hot" });
    }
}
