//! Thevenin and Norton equivalents, maximum power transfer, and a real source's sag.

fn parallel(a: f64, b: f64) -> f64 {
    a * b / (a + b)
}

fn main() {
    let (vs, r1, r2) = (12.0_f64, 6e3_f64, 3e3_f64); // a divider, seen from across the lower resistor
    let v_th = vs * r2 / (r1 + r2); // the open-circuit voltage
    let r_th = parallel(r1, r2); // with the source zeroed, the battery becomes a wire
    let i_n = v_th / r_th; // the short-circuit current: the Norton source
    println!(
        "12 V on 6k over 3k: V_th {v_th:.3} V, R_th {r_th:.0} ohm, I_N {:.3} mA, V_oc / I_sc {:.0} ohm",
        i_n * 1e3,
        v_th / i_n
    );
    for rl in [500.0, 1e3, 2e3, 4e3, 8e3] {
        let i = v_th / (r_th + rl);
        println!(
            "  load {rl:.0} ohm: {:.3} V, {:.3} mA, {:.3} mW, {:.0}% efficient",
            i * rl,
            i * 1e3,
            i * i * rl * 1e3,
            rl / (r_th + rl) * 100.0
        );
    }
    println!("  the most power, at R_L = R_th: {:.3} mW", v_th * v_th / (4.0 * r_th) * 1e3);
    for (name, v_oc, r_int, amps) in [("AA cell", 1.55, 0.15, 1.0), ("coin cell", 3.0, 15.0, 0.03)] {
        println!(
            "{name}: {v_oc:.2} V open, {r_int:.2} ohm inside; at {:.0} mA it gives {:.3} V",
            amps * 1e3,
            v_oc - amps * r_int
        );
    }
    let (v_oc, v, amps) = (1.55_f64, 1.40_f64, 1.0_f64);
    println!("measured {v_oc:.2} V open and {v:.2} V at {amps:.1} A: R_int = {:.3} ohm", (v_oc - v) / amps);
}
