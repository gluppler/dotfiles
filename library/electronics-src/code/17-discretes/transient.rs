// Short pulses. The die and its package store heat, so a pulse too short to warm them through raises
// the junction far less than the same power held steady. Datasheets plot this as a transient thermal
// impedance and often give it as resistances and time constants: Z(t) = sum Ri (1 - exp(-t / taui)).
// A single pulse of power P lasting t raises the junction by P Z(t). For a train of such pulses at duty
// cycle D, a common approximation is Z = D thJC + (1 - D) Z(t).

const RS: [f64; 3] = [0.15, 0.35, 0.50]; // C/W
const TAUS: [f64; 3] = [1e-4, 3e-3, 5e-2]; // s: a part in TO-220 with thJC = 1.0 C/W

fn z(t: f64) -> f64 {
    let mut total = 0.0;
    for i in 0..3 {
        total += RS[i] * (1.0 - (-t / TAUS[i]).exp());
    }
    total
}

fn main() {
    println!("transient thermal impedance, 1.0 C/W held steady:");
    let ts: [f64; 6] = [1e-5, 1e-4, 1e-3, 1e-2, 1e-1, 1.0];
    for t in ts {
        println!("  {:8.2} ms: {:.4} C/W", t * 1e3, z(t));
    }
    let (tc, tjmax): (f64, f64) = (75.0, 175.0);
    println!("the largest single pulse with the case at 75 C:");
    for &t in &ts[1..4] {
        println!("  {:6.2} ms: {:7.1} W", t * 1e3, (tjmax - tc) / z(t));
    }
    println!("  held steady: {:7.1} W", (tjmax - tc) / 1.0);
    println!("100 W pulses of 1 ms, case at 75 C:");
    for d in [0.0f64, 0.1, 0.5] {
        let zz = d * 1.0 + (1.0 - d) * z(1e-3);
        println!("  duty {:.1}: rise {:5.1} C, junction {:5.1} C", d, 100.0 * zz, tc + 100.0 * zz);
    }
}
