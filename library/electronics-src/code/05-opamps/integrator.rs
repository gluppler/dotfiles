//! An integrator fed a square wave, stepped through time, and a differentiator that undoes it.

/// Rounding can leave a remainder such as -4e-15 where the answer is zero; show it as zero.
fn tidy(x: f64) -> f64 {
    if x.abs() < 1e-9 {
        0.0
    } else {
        x
    }
}

fn main() {
    let (r, c, dt) = (10e3_f64, 100e-9_f64, 10e-6_f64);
    let rc = r * c;
    let mut out = 0.0;
    println!("RC {:.0} ms; input +1 V for 2 ms, then -1 V for 2 ms; steps of {:.0} us", rc * 1e3, dt * 1e6);
    for k in 1..=400 {
        let v_in = if k <= 200 { 1.0 } else { -1.0 };
        let before = out;
        out -= v_in * dt / rc; // v_out = -(1/RC) * the integral of v_in
        if k % 50 == 0 {
            let back = -rc * (out - before) / dt; // the differentiator: v = -RC dv_in/dt
            println!(
                "  {:.1} ms: in {v_in:2.0} V, integrator {:7.4} V, differentiator of that {back:7.4} V",
                k as f64 * dt * 1e3,
                tidy(out)
            );
        }
    }
}
