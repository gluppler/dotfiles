// An LED's series resistor from a pin, rounded up to a standard value; and pull-up resistors:
// the smallest a pin can pull low, the rise time on a bus, and the current drawn while low.

const E12: [i32; 12] = [10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82];

/// The smallest E12 value, from 10 ohms up, that is at least `ohms`.
fn e12_up(ohms: f64) -> i32 {
    let mut decade = 1;
    loop {
        for e in E12 {
            if (e * decade) as f64 >= ohms {
                return e * decade;
            }
        }
        decade *= 10;
    }
}

fn main() {
    let leds: [(f64, &str, f64, i32); 5] =
        [(3.3, "red", 2.0, 5), (3.3, "yellow", 2.1, 5), (5.0, "red", 2.0, 10), (5.0, "white", 3.0, 5), (3.3, "blue", 3.0, 1)];
    for (supply, colour, vf, ma) in leds {
        let r = (supply - vf) / (ma as f64 / 1000.0);
        let fit = e12_up(r);
        let current = (supply - vf) / fit as f64;
        println!(
            "{:.1} V, {:6} LED at {:.1} V, {:2} mA: R = {:5.0} ohms, fit {:3}: {:.2} mA, {:.1} mW in the resistor",
            supply,
            colour,
            vf,
            ma,
            r,
            fit,
            current * 1000.0,
            current * current * fit as f64 * 1000.0
        );
    }
    let (vdd, vol, iol, c) = (3.3, 0.4, 0.003, 50e-12); // a pin that sinks 3 mA at 0.4 V, and 50 pF of wiring
    println!("pull-up on {:.1} V: at least (V_DD - V_OL) / I_OL = {:.0} ohms", vdd, (vdd - vol) / iol);
    for r in [1000, 2200, 4700, 10000, 47000] {
        println!(
            "  {:5} ohms: rise time 2.2 R C = {:6.0} ns, {:.3} mA while held low",
            r,
            2.2 * r as f64 * c * 1e9,
            vdd / r as f64 * 1000.0
        );
    }
}
