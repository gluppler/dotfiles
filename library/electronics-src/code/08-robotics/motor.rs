//! A brushed DC motor from its constants: no-load speed, stall torque and current, the most
//! power; then speed, current, power and efficiency across the load with friction, the
//! best-efficiency point, and a gearbox.
use std::f64::consts::PI;

fn main() {
    let (v, r, k) = (12.0_f64, 2.0_f64, 0.02_f64); // volts, ohms, and k_e = k_t, in V s/rad or N m/A
    let i0 = 0.3; // the no-load current, 5% of stall: friction inside the motor
    let (w0, t_stall, i_stall) = (v / k, k * v / r, v / r);
    println!("no-load speed V/k_e = {w0:.0} rad/s, {:.0} rpm", w0 * 60.0 / (2.0 * PI));
    println!("stall: current V/R = {i_stall:.1} A, torque k_t V/R = {t_stall:.3} N m");
    println!("most power, at half the stall torque: tau_stall omega_0 / 4 = {:.2} W", t_stall * w0 / 4.0);
    println!("with friction, 0.3 A of the current turns nothing:");
    println!("  torque (N m)  speed (rpm)  current (A)  power (W)  efficiency");
    for fraction in [0.0, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 0.9] {
        let tau = fraction * (t_stall - k * i0); // output torque, as a fraction of what is left at stall
        let i = tau / k + i0;
        let w = (v - i * r) / k;
        println!(
            "  {tau:12.4}  {:11.0}  {i:11.3}  {:9.3}  {:9.1}%",
            w * 60.0 / (2.0 * PI),
            tau * w,
            tau * w / (v * i) * 100.0
        );
    }
    let (mut best, mut best_i) = (0.0, 0.0);
    for n in 0..=5700 {
        // every milliamp from I_0 to stall
        let i = i0 + n as f64 * 0.001;
        let efficiency = (k * i - k * i0) * ((v - i * r) / k) / (v * i);
        if efficiency > best {
            best = efficiency;
            best_i = i;
        }
    }
    println!("peak efficiency {:.1}% at {best_i:.3} A; sqrt(I_0 I_stall) = {:.3} A", best * 100.0, (i0 * i_stall).sqrt());
    let (n, eta) = (30, 0.8); // gear ratio and gearbox efficiency
    println!(
        "through {n}:1 gears at {:.0}%, half stall torque becomes {:.3} N m at {:.1} rpm",
        eta * 100.0,
        eta * n as f64 * t_stall / 2.0,
        w0 / 2.0 / n as f64 * 60.0 / (2.0 * PI)
    );
}
