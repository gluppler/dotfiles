// An optocoupler: an LED shining on a phototransistor across an insulating gap. The output current is
// the LED current times the current transfer ratio, IC = CTR IF, and CTR varies widely from part to part,
// falls as the LED ages and changes with temperature, so a design must work at the lowest. The pull-up
// must be large enough that this lowest current still pulls the output low: RL >= (VCC - VOL) / (CTR IF).
// A larger pull-up makes the phototransistor slower, so the speed is set by the datasheet's times at it.

const E24: [f64; 24] = [1.0, 1.1, 1.2, 1.3, 1.5, 1.6, 1.8, 2.0, 2.2, 2.4, 2.7, 3.0, 3.3, 3.6, 3.9, 4.3, 4.7, 5.1, 5.6, 6.2,
                          6.8, 7.5, 8.2, 9.1];

/// The smallest E24 value not below x.
fn above(x: f64) -> f64 {
    let mut d = 1.0;
    while d * 10.0 <= x {
        d *= 10.0;
    }
    for v in E24 {
        if v * d >= x {
            return v * d;
        }
    }
    10.0 * d
}

fn main() {
    let (vgpio, vf, want): (f64, f64, f64) = (3.3, 1.2, 0.005);
    let rled = above((vgpio - vf) / want);
    let iled = (vgpio - vf) / rled;
    println!("LED from a 3.3 V pin at 5 mA: {:.0} ohm, giving {:.2} mA", rled, iled * 1000.0);
    let (ctr, ageing, hot): (f64, f64, f64) = (0.5, 0.7, 0.8);
    let worst = ctr * ageing * hot;
    let ic = worst * iled;
    println!("CTR at least {:.0} %, kept to {:.0} % by an aged LED and {:.0} % when hot: {:.0} %, {:.2} mA", ctr * 100.0,
             ageing * 100.0, hot * 100.0, worst * 100.0, ic * 1000.0);
    let (vcc, vol): (f64, f64) = (5.0, 0.4);
    let rl = above((vcc - vol) / ic);
    println!("pull-up to 5 V for 0.4 V low: at least {:.0} ohm, use {:.0}", (vcc - vol) / ic, rl);
    let (ton, toff): (f64, f64) = (10e-6, 25e-6);
    println!("turning on in {:.0} us and off in {:.0} us at that load: about {:.1} kbit/s at most", ton * 1e6, toff * 1e6,
             1.0 / (ton + toff) / 1000.0);
}
