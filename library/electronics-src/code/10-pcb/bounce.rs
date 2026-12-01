// Supply bounce, dV = L di/dt: the dip at a chip's supply pin when its current steps, for
// decoupling capacitors placed further and further away, against the droop of the capacitor's
// own charge.

fn main() {
    let per_mm: f64 = 1e-9; // henries per millimetre of thin track, roughly, out and back
    let (step, rise): (f64, f64) = (0.1, 10e-9); // a 100 mA step in 10 ns
    println!("a {:.0} mA step in {:.0} ns: di/dt = {:.0} mA/ns", step * 1000.0, rise * 1e9, step / rise / 1e6);
    for mm in [2, 5, 10, 20, 50] {
        let dip = mm as f64 * per_mm * step / rise;
        println!(
            "  {:2} mm of path, {:2.0} nH: the pin dips {:5.0} mV, {:4.1}% of 3.3 V",
            mm,
            mm as f64 * per_mm * 1e9,
            dip * 1000.0,
            dip / 3.3 * 100.0
        );
    }
    println!(
        "with 1 ns edges the 2 mm path dips {:.0} mV: faster edges need shorter paths",
        2.0 * per_mm * step / 1e-9 * 1000.0
    );
    let allowed = 0.05 * 3.3; // 5% of the supply
    let most = allowed / (step / rise);
    println!(
        "to stay within 5%, {:.0} mV, the path may be {:.1} nH: no more than {} whole mm",
        allowed * 1000.0,
        most * 1e9,
        (most / per_mm) as i32
    );
    for c in [10e-9, 100e-9, 1e-6] {
        let charge = step * 50e-9; // the step lasting 50 ns
        println!("{:6.0} nF gives up {:.0} nC in 50 ns and droops {:6.1} mV", c * 1e9, charge * 1e9, charge / c * 1000.0);
    }
}
