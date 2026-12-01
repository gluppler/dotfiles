//! A MOSFET's drain current in its regions, its loss as a switch, and CMOS switching power.

const REGIONS: [&str; 3] = ["off", "triode", "saturation"];

/// The square-law model. Returns the current and a region: 0 off, 1 triode, 2 saturation.
fn drain_current(k: f64, vth: f64, vgs: f64, vds: f64) -> (f64, usize) {
    let vov = vgs - vth; // the overdrive above threshold
    if vov <= 0.0 {
        (0.0, 0)
    } else if vds < vov {
        (k * (vov * vds - 0.5 * vds * vds), 1)
    } else {
        (0.5 * k * vov * vov, 2)
    }
}

fn main() {
    let (k, vth) = (2.0, 1.5); // A/V^2 and V
    for vgs in [1.0, 2.5, 3.3_f64] {
        for vds in [0.2, 1.0, 3.0] {
            let (i, region) = drain_current(k, vth, vgs, vds);
            println!("v_GS {vgs:.1} V, v_DS {vds:.1} V: {i:.3} A, {}", REGIONS[region]);
        }
        if vgs > vth {
            println!("  near v_DS = 0 it is a resistor of 1 / (k (v_GS - V_th)) = {:.3} ohm", 1.0 / (k * (vgs - vth)));
        }
    }
    for (amps, r_on) in [(2.0_f64, 0.030_f64), (5.0, 0.030), (10.0, 0.025)] {
        println!("{amps:.0} A through {:.0} mohm: {:.3} W", r_on * 1e3, amps * amps * r_on);
    }
    let (alpha, c) = (0.1_f64, 1e-9_f64);
    for (vdd, f) in [(3.3_f64, 100e6_f64), (1.8, 100e6), (1.8, 50e6), (1.0, 1e9)] {
        println!(
            "CMOS, alpha {alpha:.1}, 1 nF switched, {vdd:.1} V at {:.0} MHz: {:.1} mW",
            f / 1e6,
            alpha * c * vdd * vdd * f * 1e3
        );
    }
}
