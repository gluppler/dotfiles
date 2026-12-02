// Current through cables and connectors. Copper's resistance is rho L / A, with rho = 1.72e-8 ohm m at 20 C,
// and a wire of gauge n AWG has diameter 0.127 mm x 92^((36 - n) / 39). Each contact adds tens of milliohms. A
// supply loses voltage on the way out and back, so a USB cable at 3 A drops a large part of 5 V; USB Power
// Delivery raises the voltage, not the current, for more power, and the same loss becomes a small fraction.
// Contacts in parallel share a current, but neighbours warm each other, so a connector's rating per contact
// falls when many of them carry current.
use std::f64::consts::PI;

fn main() {
    let rho = 1.72e-8;
    println!("  AWG   diameter mm   area mm2   mohm per m");
    let mut loops: Vec<(i32, f64)> = Vec::new();
    for n in [20, 24, 28, 32] {
        let d = 0.127 * 92f64.powf((36 - n) as f64 / 39.0);
        let a = PI * d * d / 4.0;
        println!("{:5}{:14.3}{:11.4}{:13.1}", n, d, a, rho / (a * 1e-6) * 1000.0);
        loops.push((n, 2.0 * rho / (a * 1e-6) + 4.0 * 0.030));
    }
    println!("a 1 m USB cable: power and ground wires, and four contacts of 30 mohm");
    println!("  AWG   loop ohm   drop in V at 0.5 A   1.5 A     3 A     5 A");
    for &(n, loop_) in &loops[..3] {
        println!("{:5}{:11.3}{:21.2}{:8.2}{:8.2}{:8.2}", n, loop_, loop_ * 0.5, loop_ * 1.5, loop_ * 3.0, loop_ * 5.0);
    }
    let loop_ = loops[1].1;
    println!("USB Power Delivery through the AWG 24 cable");
    println!("  contract      W   lost W   lost %");
    let contracts: [(f64, f64); 6] = [(5.0, 3.0), (9.0, 3.0), (15.0, 3.0), (20.0, 3.0), (20.0, 5.0), (48.0, 5.0)];
    for (v, i) in contracts {
        let lost = i * i * loop_;
        println!("  {:3.0} V {:.0} A{:6.0}{:9.2}{:9.1}", v, i, v * i, lost, lost / (v * i) * 100.0);
    }
    let pins = (10.0f64 / (3.0 * 0.7)).ceil();
    println!("10 A on a 2.54 mm header rated 3 A a pin, 70 % when every pin carries current: {:.0} pins each way", pins);
}
