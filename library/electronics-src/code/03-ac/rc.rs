//! An RC circuit charging and discharging, step by time constant, and the time to reach a threshold.

fn main() {
    let (r, c, v) = (10e3_f64, 100e-6_f64, 5.0_f64);
    let tau = r * c;
    println!("10k and 100 uF from {v:.0} V: tau = {tau:.2} s, first current {:.2} mA", v / r * 1e3);
    for n in 1..=5 {
        let t = n as f64 * tau;
        let fall = (-t / tau).exp();
        let up = v * (1.0 - fall);
        println!(
            "  t = {n} tau: charged to {up:.3} V ({:.1}%), {:.3} V left discharging ({:.1}%), current {:.4} mA",
            up / v * 100.0,
            v * fall,
            fall * 100.0,
            v / r * fall * 1e3
        );
    }
    for vth in [1.0, 2.5, 4.0_f64] {
        // Solve v (1 - e^(-t/tau)) = vth for t.
        println!("  reaches {vth:.1} V after {:.3} s", -tau * (1.0 - vth / v).ln());
    }
}
