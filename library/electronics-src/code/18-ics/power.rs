// Where a chip's power goes. Charging and discharging the capacitance it switches costs P = a C V^2 f, where
// a C is the capacitance switched each clock; leakage costs V I_leak, and the leakage current climbs steeply with
// the supply. The fastest clock a supply allows follows the alpha-power law, f_max proportional to
// (V - VT)^k / V, so lowering the voltage slows the chip. Energy per clock cycle, P / f, falls with the voltage
// until leakage, spread over ever slower cycles, takes over: there is a voltage of least energy per operation.
const CEFF: f64 = 0.5e-9;
const VT: f64 = 0.35;
const K: f64 = 1.3;
const F1: f64 = 2.8e9;

fn fmax(v: f64) -> f64 {
    F1 * ((v - VT).powf(K) / v) / (1.0 - VT).powf(K)
}

fn leak(v: f64) -> f64 {
    0.08 * ((v - 1.0) / 0.3).exp()
}

fn main() {
    println!("one core: switched capacitance 0.5 nF, VT 0.35 V, 2.8 GHz at 1.0 V");
    println!("  supply    clock    dynamic   leakage    total   per cycle");
    for v in [0.37, 0.40, 0.45, 0.60, 0.80, 1.00, 1.10] {
        let f = fmax(v);
        let (dyn_p, lk): (f64, f64) = (CEFF * v * v * f, v * leak(v));
        println!("  {:.2} V {:6.3} GHz {:7.3} W {:7.4} W {:7.3} W {:7.1} pJ", v, f / 1e9, dyn_p, lk, dyn_p + lk,
                 (dyn_p + lk) / f * 1e12);
    }
    let (mut best, mut vbest): (f64, f64) = (1.0, 0.0);
    for i in 36..111 {
        let v = i as f64 / 100.0;
        let e = (CEFF * v * v * fmax(v) + v * leak(v)) / fmax(v);
        if e < best {
            best = e;
            vbest = v;
        }
    }
    println!("least energy per cycle: {:.1} pJ at {:.2} V, {:.3} GHz", best * 1e12, vbest, fmax(vbest) / 1e9);
    let (cycles, deadline): (f64, f64) = (1.2e9, 1.0);
    let (mut lo, mut hi): (f64, f64) = (0.36, 1.10);
    for _ in 0..50 {
        let mid = (lo + hi) / 2.0;
        if fmax(mid) < cycles / deadline {
            lo = mid;
        } else {
            hi = mid;
        }
    }
    let v = hi;
    let slow = cycles * (CEFF * v * v + v * leak(v) / fmax(v));
    let busy = cycles / fmax(1.0);
    let fast = cycles * (CEFF + leak(1.0) / fmax(1.0));
    println!("1.2 billion cycles due in 1 s:");
    println!("  slowed to {:.3} V and 1.2 GHz: {:.3} J", v, slow);
    println!("  at 1.0 V, done in {:.3} s, then power-gated at 2 mW: {:.3} J", busy, fast + 0.002 * (deadline - busy));
    println!("  at 1.0 V, then idling with the clock stopped but leaking: {:.3} J", fast + leak(1.0) * (deadline - busy));
}
