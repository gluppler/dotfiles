//! A photodiode's transimpedance amplifier, and an instrumentation amplifier reading a load cell.

fn main() {
    let (rf, rail) = (1e6_f64, 3.3_f64);
    for i_p in [10e-9, 100e-9, 1e-6, 5e-6_f64] {
        let v = i_p * rf;
        if v <= rail {
            println!("photodiode {:5.0} nA through 1M: {v:.3} V", i_p * 1e9);
        } else {
            println!("photodiode {:5.0} nA through 1M: {v:.3} V asked, clipped at {rail:.1} V", i_p * 1e9);
        }
    }
    for rg in [49.4, 499.0, 5490.0_f64] {
        println!("AD620 with R_G {rg:6.1} ohm: gain {:6.1}", 1.0 + 49.4e3 / rg);
    }
    // A 2 mV/V load cell, 5 V across it, 10 kg full scale.
    let (sensitivity, excitation, capacity) = (2e-3_f64, 5.0_f64, 10.0_f64);
    let gain = 1.0 + 49.4e3 / 499.0;
    for kg in [0.0, 2.5, 10.0_f64] {
        let v_in = sensitivity * excitation * kg / capacity;
        println!("load cell at {kg:4.1} kg: {:.3} mV in, {:.4} V out at gain {gain:.1}", v_in * 1e3, v_in * gain);
    }
}
