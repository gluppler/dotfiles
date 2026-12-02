// An input series resistor: the least that keeps the clamp diode's current within 1 mA, the
// standard value above it, the power it takes, and the filter it makes with the pin.
use std::f64::consts::PI;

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
    let clamp = 0.001; // A the clamp diode may carry
    let inputs: [(i32, f64); 4] = [(12, 3.3), (24, 3.3), (12, 5.0), (48, 5.0)];
    for (vin, vdd) in inputs {
        let least = (vin as f64 - vdd - 0.3) / clamp;
        let fit = e12_up(least);
        let current = (vin as f64 - vdd - 0.3) / fit as f64;
        println!(
            "{:2} V into a {:.1} V pin: at least {:5.0} ohms, fit {:5}: {:.2} mA, {:5.2} mW; with 10 pF of pin, a cutoff of {:.2} MHz",
            vin,
            vdd,
            least,
            fit,
            current * 1000.0,
            current * current * fit as f64 * 1000.0,
            1.0 / (2.0 * PI * fit as f64 * 10e-12) / 1e6
        );
    }
}
