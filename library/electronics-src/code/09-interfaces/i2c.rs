// I2C pull-ups: the smallest resistor a driver can pull low and the largest that still rises in
// time, for each mode and bus capacitance; pull-ups in parallel; and the wired AND of
// open-drain outputs.

fn main() {
    println!(
        "0.8473 is ln(0.7 / 0.3) = {:.4}: rising from 30% to 70% takes R C ln(0.7 / 0.3)",
        (0.7f64 / 0.3).ln()
    );
    let (vdd, vol): (f64, f64) = (3.3, 0.4);
    let modes: [(&str, f64, f64); 3] = [("standard", 1000e-9, 0.003), ("fast", 300e-9, 0.003), ("fast-mode plus", 120e-9, 0.020)];
    for (name, t_r, i_ol) in modes {
        let r_min = (vdd - vol) / i_ol;
        for c_b in [50e-12, 100e-12, 200e-12, 400e-12] {
            let r_max = t_r / (0.8473 * c_b);
            let verdict = if r_max >= r_min { "works" } else { "too much capacitance" };
            println!("{:14} {:3.0} pF: R from {:4.0} to {:5.0} ohms, {}", name, c_b * 1e12, r_min, r_max, verdict);
        }
    }
    let r_min = (vdd - vol) / 0.003;
    let boards: [(&str, f64); 2] =
        [("three boards with 4.7k each", 3.0 / 4700.0), ("and a 2.2k on the main board", 3.0 / 4700.0 + 1.0 / 2200.0)];
    for (words, conductance) in boards {
        let r = 1.0 / conductance;
        println!("{}: {:4.0} ohms in parallel, {} for fast mode", words, r, if r >= r_min { "fine" } else { "too strong" });
    }
    println!("open drain: each output pulls low or lets go, and the pull-up raises the line");
    for a in 0..2 {
        for b in 0..2 {
            // 1: lets go
            let wa = if a == 1 { "lets go  " } else { "pulls low" };
            let wb = if b == 1 { "lets go  " } else { "pulls low" };
            println!("  A {}, B {}: line {}", wa, wb, a & b);
        }
    }
}
