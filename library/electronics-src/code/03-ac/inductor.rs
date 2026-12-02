//! An inductor's voltage and energy, the RL current rise, and an ideal transformer.

fn main() {
    let (l, di, dt) = (10e-3_f64, 0.1_f64, 1e-6_f64);
    println!("10 mH whose {:.0} mA stops in {:.0} us: v = L di/dt = {:.0} V", di * 1e3, dt * 1e6, l * di / dt);
    let (v, r, l) = (12.0_f64, 10.0_f64, 100e-3_f64);
    let tau = l / r;
    println!("12 V across 10 ohm and 100 mH: tau = {:.0} ms, current heads for {:.2} A", tau * 1e3, v / r);
    for n in 1..=5 {
        let t = n as f64 * tau;
        let i = v / r * (1.0 - (-t / tau).exp());
        println!("  t = {n} tau: {i:.4} A, storing {:.2} mJ", 0.5 * l * i * i * 1e3);
    }
    for (vp, vs, load) in [(230.0_f64, 12.0_f64, 4.0_f64), (120.0, 5.0, 1.0)] {
        let n = vp / vs; // turns ratio N_p / N_s
        let i_s = vs / load;
        println!(
            "{vp:.0} V to {vs:.0} V: {n:.2} turns to 1; {i_s:.2} A out takes {:.1} mA in; \
             the {load:.0} ohm load looks like {:.0} ohm",
            i_s / n * 1e3,
            n * n * load
        );
    }
    let n = 10.0_f64;
    println!("an 8 ohm speaker through a {n:.0}:1 transformer looks like {:.0} ohm", n * n * 8.0);
}
