// Regulators: a linear regulator's heat and efficiency; a synchronous buck converter run step by
// step through its switching cycles, against D V_in and the ripple formulas; and boost duty cycles.

fn main() {
    let (vin, vout, load): (f64, f64, f64) = (12.0, 3.3, 1.0);
    println!(
        "linear, {:.0} V to {:.1} V at {:.0} A: {:.1} W of heat, {:.1}% efficient",
        vin,
        vout,
        load,
        (vin - vout) * load,
        vout / vin * 100.0
    );
    let (fs, inductor, capacitor, resistor): (f64, f64, f64, f64) = (500e3, 10e-6, 100e-6, 3.3); // a 1 A load
    let d = vout / vin;
    let steps = 40; // time steps in each switching period
    let on = (d * steps as f64 + 0.5) as i32; // steps with the switch on: 11, so D = 0.275 exactly
    let dt = 1.0 / fs / steps as f64;
    let (mut il, mut vc) = (0.0f64, 0.0f64);
    let (mut low, mut high, mut v_low, mut v_high, mut total) = (0.0f64, 0.0f64, 0.0f64, 0.0f64, 0.0f64);
    println!("buck at D = {:.3}, from rest:", on as f64 / steps as f64);
    for period in 1..=4000 {
        low = 1e9;
        high = -1e9;
        v_low = 1e9;
        v_high = -1e9;
        total = 0.0;
        for k in 0..steps {
            let vsw = if k < on { vin } else { 0.0 }; // the switch node: V_in, or ground through the lower switch
            il += (vsw - vc) / inductor * dt; // L di/dt = v_sw - v_out
            vc += (il - vc / resistor) / capacitor * dt; // C dv/dt = i_L - v_out / R
            if il < low {
                low = il;
            }
            if il > high {
                high = il;
            }
            if vc < v_low {
                v_low = vc;
            }
            if vc > v_high {
                v_high = vc;
            }
            total += vc;
        }
        if matches!(period, 50 | 250 | 500 | 1000 | 2000 | 4000) {
            println!(
                "  after {:3.1} ms: V_out {:.4} V, inductor current {:.4} to {:.4} A",
                period as f64 * 2.0 / 1000.0,
                total / steps as f64,
                low,
                high
            );
        }
    }
    println!("settled: V_out {:.4} V against D V_in = {:.4} V", total / steps as f64, on as f64 / steps as f64 * vin);
    println!(
        "inductor ripple {:.4} A against (V_in - V_out) D / (f_s L) = {:.4} A",
        high - low,
        (vin - vout) * d / (fs * inductor)
    );
    println!(
        "output ripple {:.3} mV against dI / (8 f_s C) = {:.3} mV",
        (v_high - v_low) * 1000.0,
        (high - low) / (8.0 * fs * capacitor) * 1000.0
    );
    for target in [5.0, 9.0, 12.0] {
        println!("boost from a 3.7 V cell to {:4.1} V: D = 1 - V_in / V_out = {:.3}", target, 1.0 - 3.7 / target);
    }
}
