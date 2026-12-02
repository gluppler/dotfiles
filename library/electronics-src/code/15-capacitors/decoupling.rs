// Decoupling an IC. Supplying a step of current dI for a time dt while the rail falls by no more
// than dV takes C >= dI dt / dV. The network must also stay below a target impedance Zt = k dV / dI;
// n equal capacitors in parallel give n C and L / n, so n >= 2 L / (Zt tr) of them hold it under the
// target up to 1 / (pi tr). Two different values in parallel resonate against each other between
// their own resonances, at f = 1 / (2 pi sqrt((L1 + L2) C1 C2 / (C1 + C2))), where the impedance peaks.
use std::f64::consts::PI;

// |Z| of two branches, each C, L and R in series, in parallel: |Za Zb| / |Za + Zb|.
fn pair(fq: f64, a: [f64; 3], b: [f64; 3]) -> f64 {
    let w = 2.0 * PI * fq;
    let (xa, xb) = (w * a[1] - 1.0 / (w * a[0]), w * b[1] - 1.0 / (w * b[0]));
    (a[2] * b[2] - xa * xb).hypot(a[2] * xb + xa * b[2]) / (a[2] + b[2]).hypot(xa + xb)
}

fn main() {
    // V, allowed droop, A, s, regulator response
    let (rail, share, step, rise, settle): (f64, f64, f64, f64, f64) = (1.0, 0.03, 4.0, 1e-9, 2e-6);
    let droop = rail * share;
    println!("a {:.0} A step on a {:.1} V rail, held within {:.0}% ({:.0} mV):", step, rail, share * 100.0, droop * 1000.0);
    println!("  for one {:.0} ns edge: C >= {:.3} uF", rise * 1e9, step * rise / droop * 1e6);
    println!("  until the regulator answers in {:.0} us: C >= {:.1} uF of bulk", settle * 1e6, step * settle / droop * 1e6);
    let zt = 2.0 * droop / step; // k = 2: about half the current of an edge lies below 1 / (pi tr)
    let ell = 1.25e-9; // each capacitor as mounted: its own ESL with its pads and vias
    let count = (2.0 * ell / (zt * rise)).ceil() as i32;
    println!("  target {:.1} mOhm up to {:.0} MHz: at least {} capacitors of {:.2} nH", zt * 1000.0, 1.0 / (PI * rise) / 1e6,
             count, ell * 1e9);
    println!("plane pair of 3807 pF holds a 2 W, 1.8 V load within 5% for {:.2} ns", 3807e-12 * 0.05 * 1.8 * 1.8 / 2.0 * 1e9);
    let (big, small, twin): ([f64; 3], [f64; 3], [f64; 3]) =
        ([1e-6, 1e-9, 0.010], [10e-9, 1e-9, 0.010], [1e-6, 1e-9, 0.010]);
    println!("1 uF with 1 nH alone resonates at {:.2} MHz", 1.0 / (2.0 * PI * (big[1] * big[0]).sqrt()) / 1e6);
    println!("10 nF with 1 nH alone resonates at {:.2} MHz", 1.0 / (2.0 * PI * (small[1] * small[0]).sqrt()) / 1e6);
    let far = 1.0 / (2.0 * PI * ((big[1] + small[1]) * big[0] * small[0] / (big[0] + small[0])).sqrt());
    println!("together they resonate against each other at {:.2} MHz, where |Z| = {:.3} Ohm", far / 1e6,
             pair(far, big, small));
    println!("    MHz   1 uF + 10 nF   1 uF + 1 uF");
    for fq in [1e6, 3e6, 10e6, 20e6, 30e6, far, 40e6, 50e6, 100e6, 300e6] {
        println!("{:7.2}   {:10.4}   {:10.4}", fq / 1e6, pair(fq, big, small), pair(fq, big, twin));
    }
}
