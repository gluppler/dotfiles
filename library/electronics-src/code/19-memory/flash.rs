// Flash keeps a bit as charge trapped above a transistor's channel, which shifts the threshold voltage at
// which the transistor turns on. Storing n bits in a cell needs 2^n threshold states in the same window, so the
// spacing between states shrinks as window / (2^n - 1); each extra bit needs more read references, slower and
// more careful programming, and tolerates fewer erase cycles. A drive's endurance, in terabytes written, is
// capacity x erase cycles / write amplification. Drives hide spare blocks: a "1 TB" drive built from 1024 GiB of
// flash keeps the difference for its own use.
fn main() {
    let names = ["SLC", "MLC", "TLC", "QLC"];
    let cycles = [100000, 10000, 3000, 1000];
    let window = 6.0;
    println!("threshold window {:.1} V", window);
    println!("cell  bits  states  read references  spacing mV  erase cycles");
    for i in 0..4 {
        let states = 1 << (i + 1);
        println!("{:<4}{:6}{:8}{:17}{:12.0}{:14}", names[i], i + 1, states, states - 1,
                 window / (states - 1) as f64 * 1000.0, cycles[i]);
    }
    let (cap, waf, daily) = (1000.0, 2.0, 50.0);
    println!("a {:.0} GB drive, write amplification {:.1}, {:.0} GB written a day", cap, waf, daily);
    println!("cell  TB written  years  drive writes per day over 5 years");
    for i in 0..4 {
        let tbw: f64 = cap * cycles[i] as f64 / waf / 1000.0;
        println!("{:<4}{:12.0}{:7.1}{:12.2}", names[i], tbw, tbw * 1000.0 / daily / 365.0, tbw / (cap / 1000.0 * 365.0 * 5.0));
    }
    let (sd, card, waf) = (32.0, 1000.0, 10.0);
    let written: f64 = sd * card / waf;
    println!("a {:.0} GB TLC card, {:.0} cycles, small random writes amplified {:.0} times: {:.0} GB in all", sd, card,
             waf, written);
    for day in [1.0, 10.0] {
        println!("  {:.0} GB a day: {:.0} days, {:.1} years", day, written / day, written / day / 365.0);
    }
    let raw = 1024.0 * 1073741824.0 / 1e9;
    println!("1024 GiB of flash = {:.1} GB; sold as 1000 GB, it keeps {:.2} % spare", raw, (raw - 1000.0) / 1000.0 * 100.0);
}
