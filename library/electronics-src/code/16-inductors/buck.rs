// Choosing a buck converter's inductor. The inductor current rises while the switch joins it to the
// input and falls while it joins it to ground, by dI = (Vin - Vout) D / (L f) each cycle, where
// D = Vout / Vin. A ripple of 20 to 40 % of the load current is usual. The peak, I + dI / 2, must stay
// below the saturation current, and the rms, sqrt(I^2 + dI^2 / 12), heats the winding resistance.
// The last part steps the inductor current one clock at a time, in whole units, as hardware would.

fn main() {
    let (vin, iout, f, dcr): (f64, f64, f64, f64) = (12.0, 3.0, 500e3, 0.020); // V, A, Hz, ohm
    let e6: [f64; 9] = [1.0, 1.5, 2.2, 3.3, 4.7, 6.8, 10.0, 15.0, 22.0]; // uH
    println!("12 V in, 3 A out, 500 kHz, aiming for 30 % ripple:");
    for vout in [5.0f64, 3.3, 1.2] {
        let d = vout / vin;
        let want = (vin - vout) * d / (f * 0.3 * iout);
        let mut ell = 0.0;
        for value in e6 {
            if value * 1e-6 >= want {
                ell = value * 1e-6;
                break;
            }
        }
        let ripple = (vin - vout) * d / (ell * f);
        let rms = (iout * iout + ripple * ripple / 12.0).sqrt();
        println!("  {:.1} V: D {:.3}, L >= {:.2} uH, use {:.1} uH: ripple {:.3} A, peak {:.3} A, rms {:.3} A, {:.0} mW in 20 mOhm",
                 vout, d, want * 1e6, ell * 1e6, ripple, iout + ripple / 2.0, rms, rms * rms * dcr * 1000.0);
    }
    // 200 clocks of 10 ns a cycle; the switch is on for 55 of them, D = 0.275 = 3.3 / 12. With 4.7 uH the
    // current climbs (12 - 3.3) V x 10 ns / 4.7 uH a clock while on and falls 3.3 V x 10 ns / 4.7 uH while
    // off: 145 and 55 units of the same size, so a cycle ends where it began.
    let unit = (12.0 - 3.3) * 10e-9 / 4.7e-6 / 145.0;
    let (mut count, mut units, mut low, mut high) = (0, 0i32, 0i32, 0i32);
    let mut ends: Vec<i32> = Vec::new();
    for _ in 0..600 {
        units += if count < 55 { 145 } else { -55 };
        count = if count == 199 { 0 } else { count + 1 };
        low = low.min(units);
        high = high.max(units);
        if count == 0 {
            ends.push(units);
        }
    }
    println!("stepped model, 200 clocks a cycle, on for 55: +145 units a clock on, -55 off");
    println!("  at the end of each cycle: {} {} {} units, so no drift", ends[0], ends[1], ends[2]);
    let swing = (high - low) as f64 * unit;
    println!("  swing {} units of {:.4} mA = {:.3} A, from {:.3} to {:.3} A about 3 A", high - low, unit * 1000.0, swing,
             iout - swing / 2.0, iout + swing / 2.0);
}
