// Transformers. An ideal transformer with N1 and N2 turns gives V2 = V1 N2 / N1 and I2 = I1 N1 / N2,
// so a load Z_L looks like (N1 / N2)^2 Z_L from the primary. The flux the core can carry limits the
// volts per turn: for a sine, V_rms = 4.44 f N A_e B_peak, and for a square wave the 4.44 becomes 4.
// A current transformer gives a secondary current I_p / N into a burden resistor. A flyback
// transformer stores L I_pk^2 / 2 in its gap each cycle and so passes P = L I_pk^2 f / 2.

fn main() {
    println!("230 V to 12 V: turns ratio {:.2} to 1", 230.0 / 12.0);
    println!("an 8 ohm speaker through a 10:1 transformer looks like {:.0} ohm", 8.0 * 10.0 * 10.0);
    let (f, ae, bpk): (f64, f64, f64) = (50.0, 10e-4, 1.2); // Hz, m^2 (10 cm2 of steel), T
    let per_volt = 1.0 / (4.44 * f * ae * bpk);
    let primary = (230.0 * per_volt).ceil() as i32;
    println!("mains, 50 Hz, 10 cm2 of steel at 1.2 T: {:.3} turns a volt, {} turns for 230 V", per_volt, primary);
    for regulation in [0.05f64, 0.10] {
        let secondary = (12.0 * (1.0 + regulation) * per_volt).ceil() as i32;
        println!("  12 V at full load with {:.0} % regulation: {} turns, {:.2} V unloaded", regulation * 100.0, secondary,
                 secondary as f64 / per_volt);
    }
    for (fq, b) in [(100e3f64, 0.10f64), (500e3, 0.05)] {
        println!("ferrite, {:.0} kHz, 50 mm2 at {:.0} mT: {:.2} V a turn for a square wave", fq / 1e3, b * 1000.0,
                 4.0 * fq * 50e-6 * b);
    }
    let ratio = 1000;
    for burden in [10.0f64, 50.0] {
        println!("current transformer 1:{}, 20 A through it, into {:.0} ohm: {:.0} mA, {:.2} V", ratio, burden,
                 20.0 / ratio as f64 * 1000.0, 20.0 / ratio as f64 * burden);
    }
    let (ell, f): (f64, f64) = (200e-6, 100e3);
    for ipk in [1.0f64, 1.5] {
        println!("flyback, 200 uH at 100 kHz, peak {:.1} A: {:.1} uJ a cycle, {:.1} W", ipk, ell * ipk * ipk / 2.0 * 1e6,
                 ell * ipk * ipk * f / 2.0);
    }
    println!("for 30 W the peak must reach {:.3} A", (2.0 * 30.0 / (ell * f)).sqrt());
}
