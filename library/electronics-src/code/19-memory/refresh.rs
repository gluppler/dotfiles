// A DRAM cell is a capacitor Cs behind one transistor. Reading joins it to a bit line of capacitance Cb that was
// precharged to VDD/2, and the charge shares: the bit line moves by (V_cell - VDD/2) Cs / (Cs + Cb), about a tenth
// of a volt, which a sense amplifier detects and then drives to the full level, writing the cell back. Leakage
// drains a stored 1, so every row must be refreshed before its signal falls below what the sense amplifier can
// trust. A DDR4 chip refreshes all its rows with 8192 commands every 64 ms, one each tREFI, and each takes tRFC,
// during which the chip can do nothing else; above 85 C leakage is faster and the rate doubles.
fn main() {
    let (vdd, cs): (f64, f64) = (1.2, 25.0);
    println!("cell {:.0} fF, VDD {:.1} V, bit line precharged to {:.1} V", cs, vdd, vdd / 2.0);
    println!("  bit line / cell   signal for a 1, mV");
    for ratio in [2, 4, 6, 10] {
        println!("{:9}{:18.1}", ratio, (vdd - vdd / 2.0) / (1 + ratio) as f64 * 1000.0);
    }
    let (need, ratio): (f64, i32) = (0.040, 4);
    let vmin = vdd / 2.0 + need * (1 + ratio) as f64;
    let q = cs * (vdd - vmin);
    println!("a sense amplifier needing {:.0} mV with a {}:1 bit line accepts a cell down to {:.2} V: {:.1} fC may leak",
             need * 1000.0, ratio, vmin, q);
    println!("  leakage fA   retention ms");
    for leak in [1, 10, 50, 150] {
        println!("{:10}{:15.1}", leak, q / leak as f64 * 1000.0);
    }
    let base = q / 150.0 * 1000.0;
    println!("the 150 fA cell, leakage doubling each 10 C: {:.1} ms at 75 C, {:.1} ms at 85 C, {:.1} ms at 95 C",
             base * 2.0, base, base / 2.0);
    println!("refresh: 8192 commands per window; a 65536-row bank refreshes 8 rows each time");
    println!("  chip          window ms  tREFI ns  tRFC ns  busy %  busy above 85 C, %");
    let names = ["DDR4 4 Gb", "DDR4 8 Gb", "DDR4 16 Gb", "DDR5 16 Gb", "DDR5 32 Gb"];
    let windows = [64, 64, 64, 32, 32];
    let trfcs = [260, 350, 550, 295, 410];
    for i in 0..5 {
        let trefi = windows[i] as f64 * 1e6 / 8192.0;
        let trfc = trfcs[i] as f64;
        println!("  {:<12}{:10}{:10.3}{:9}{:8.2}{:12.2}", names[i], windows[i], trefi, trfcs[i], trfc / trefi * 100.0,
                 trfc / (trefi / 2.0) * 100.0);
    }
}
