//! Charge, current, voltage, power and energy, and how long a battery lasts.

/// Charge on one electron, in coulombs.
const ELECTRON: f64 = 1.602176634e-19;

/// E = Q V, with the charge in ampere-hours.
fn energy_wh(capacity_mah: f64, volts: f64) -> f64 {
    capacity_mah / 1000.0 * volts
}

/// t = Q / I_avg.
fn runtime_h(capacity_mah: f64, current_ma: f64) -> f64 {
    capacity_mah / current_ma
}

fn main() {
    let amps = 0.001;
    println!("1 mA is {:.3} x 10^15 electrons a second", amps / ELECTRON / 1e15);
    let (coulombs, volts) = (2.0_f64, 5.0_f64);
    println!("{coulombs:.0} C lifted through {volts:.0} V gains {:.0} J", coulombs * volts);
    let watts = volts * 0.2;
    println!("5 V at 200 mA is {watts:.2} W; for an hour that is {:.0} J, or {watts:.2} Wh", watts * 3600.0);
    for (mah, cell_v, loads) in [(2000, 3.7, [200, 50, 10]), (220, 3.0, [10, 2, 1])] {
        println!("{mah} mAh at {cell_v:.1} V holds {:.2} Wh", energy_wh(mah as f64, cell_v));
        for ma in loads {
            println!("  at {ma} mA it lasts about {:.1} h", runtime_h(mah as f64, ma as f64));
        }
    }
}
