//! A bipolar transistor's currents, a saturated switch, and the gain of a common-emitter stage.

/// Thermal voltage near 27 C.
const VT: f64 = 0.02585;

fn main() {
    let (beta, i_b) = (150.0_f64, 20e-6_f64);
    let i_c = beta * i_b;
    println!(
        "beta {beta:.0} and I_B {:.0} uA: I_C {:.2} mA, I_E {:.2} mA, I_C / I_E {:.4}",
        i_b * 1e6,
        i_c * 1e3,
        (i_c + i_b) * 1e3,
        i_c / (i_c + i_b)
    );

    // The page's switch: a 3.3 V pin through 1k drives the base; the collector feeds a red LED from 5 V.
    let (v_in, r_b, r_c) = (3.3_f64, 1e3_f64, 150.0_f64);
    let i_b = (v_in - 0.7) / r_b;
    let i_c = (5.0 - 2.0 - 0.1) / r_c; // LED 2 V, saturated transistor 0.1 V
    println!(
        "switch: I_B {:.2} mA, I_C {:.2} mA, forced gain {:.1}; at beta 100 it needs only {:.3} mA",
        i_b * 1e3,
        i_c * 1e3,
        i_c / i_b,
        i_c / 100.0 * 1e3
    );
    println!("  for a forced gain of 10, R_B at most {:.0} ohm", (v_in - 0.7) / (i_c / 10.0));

    for i_c in [0.1e-3, 1e-3, 5e-3_f64] {
        let gm = i_c / VT;
        let r_c = 2.5 / i_c; // drops half of a 5 V supply at the operating point
        println!("I_C {:.1} mA: g_m {:7.2} mS, R_C {r_c:6.0} ohm, A_v {:.1}", i_c * 1e3, gm * 1e3, -gm * r_c);
    }
    println!("  the gain is the voltage across R_C over V_T, whatever the current");
}
