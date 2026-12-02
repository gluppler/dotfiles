//! PID control of three lags in a row, the plant 1/(s + 1)^3, as the graph on this page:
//! P, PI and PID gains, and the Ziegler-Nichols rule.
use std::f64::consts::PI;

const STEPS: usize = 2000;
const DT: f64 = 0.01;

/// The step response under PID control, at t = 0, DT, 2 DT and so on.
fn simulate(kp: f64, ki: f64, kd: f64) -> Vec<f64> {
    let (low, high) = (-10.0, 10.0);
    let (mut integral, mut last, mut x) = (0.0, None, [0.0_f64; 3]);
    let mut ys = vec![0.0];
    for _ in 0..STEPS {
        let error = 1.0 - x[2];
        // Differentiate the measurement, not the error: no kick when the setpoint jumps.
        let rate = match last {
            None => 0.0,
            Some(previous) => (x[2] - previous) / DT,
        };
        last = Some(x[2]);
        let trial = integral + ki * error * DT;
        let mut u = kp * error + trial - kd * rate;
        if low < u && u < high {
            integral = trial; // anti-windup: stop integrating while the output is pinned
        }
        u = u.clamp(low, high);
        x[0] += (u - x[0]) * DT;
        x[1] += (x[0] - x[1]) * DT;
        x[2] += (x[1] - x[2]) * DT;
        ys.push(x[2]);
    }
    ys
}

fn summary(name: &str, kp: f64, ki: f64, kd: f64) -> f64 {
    let ys = simulate(kp, ki, kd);
    let steady = ys[STEPS];
    let peak = ys.iter().fold(ys[0], |a, &b| a.max(b));
    let rise = ys.iter().position(|&v| v >= 0.9 * steady).unwrap() as f64 * DT;
    let settle = ys.iter().rposition(|&v| (v - steady).abs() > 0.02 * steady).map_or(0.0, |i| i as f64 * DT);
    println!(
        "{name:3} K_p {kp:.2}, K_i {ki:.2}, K_d {kd:.2}: final {steady:.3}, peak {peak:.3}, 90% at {rise:5.2} s, \
         within 2% after {settle:5.2} s"
    );
    steady
}

fn main() {
    let steady = summary("P", 2.0, 0.0, 0.0);
    println!("    e_ss = 1 / (1 + K_p P(0)) = {:.3}, and 1 - final = {:.3}", 1.0 / (1.0 + 2.0), 1.0 - steady);
    summary("PI", 1.2, 0.5, 0.0);
    summary("PID", 3.0, 0.7, 2.5);
    let (ku, tu) = (8.0, 2.0 * PI / 3.0_f64.sqrt());
    let (kp, ti, td) = (0.6 * ku, tu / 2.0, tu / 8.0);
    println!("Ziegler-Nichols from K_u {ku:.0}, T_u {tu:.3} s: K_p {kp:.2}, K_i {:.3}, K_d {:.3}", kp / ti, kp * td);
    summary("Z-N", 4.8, 2.65, 2.18);
}
