// Phase control. A triac across the mains, fired some time after each zero crossing, conducts for
// the rest of that half cycle and stops when its current falls through zero. Fired at the angle a (0 at
// the crossing, pi at the end of the half cycle), a resistive load gets the fraction
// 1 - a / pi + sin(2 a) / (2 pi) of the full power, and the square root of that of the full rms voltage.
// The delay after a crossing is a / (2 pi f). The hardware counts clocks from each zero-crossing pulse
// and gives the triac's gate a short pulse when the count reaches the delay it is set to.

use std::f64::consts::PI;

fn fraction(a: f64) -> f64 {
    1.0 - a / PI + (2.0 * a).sin() / (2.0 * PI)
}

fn main() {
    let (volts, hz, watts): (f64, f64, f64) = (230.0, 50.0, 1000.0);
    println!("a 1000 W heater on 230 V, 50 Hz:");
    println!("  angle     delay     power    rms");
    for degrees in (0..=150).step_by(30) {
        let a = degrees as f64 * PI / 180.0;
        let share = fraction(a);
        println!("  {:4} {:7.2} ms {:7.1} W {:6.1} V", degrees, a / (2.0 * PI * hz) * 1000.0, watts * share,
                 volts * share.sqrt());
    }
    println!("the angle for a given power, found by halving the interval:");
    for want in [0.25f64, 0.5, 0.75] {
        let (mut lo, mut hi) = (0.0f64, PI);
        for _ in 0..60 {
            let mid = (lo + hi) / 2.0;
            if fraction(mid) > want {
                lo = mid;
            } else {
                hi = mid;
            }
        }
        println!("  {:3.0} %: {:5.1} degrees, {:4.2} ms after the crossing", want * 100.0, lo * 180.0 / PI,
                 lo / (2.0 * PI * hz) * 1000.0);
    }
    const HALF: i32 = 100;
    const WIDTH: i32 = 3;
    const IDLE: i32 = 255;
    let delays: [i32; 3] = [20, 50, 80];
    let (mut count, mut last) = (IDLE, 0);
    println!("a firing counter at 10 kHz, {} clocks to each half cycle, the delay changed each half cycle:", HALF);
    for clock in 0..3 * HALF {
        let zc = clock % HALF == 0;
        let delay = delays[(clock / HALF) as usize];
        let gate = if delay <= count && count < delay + WIDTH { 1 } else { 0 };
        count = if zc { 0 } else if count != IDLE { count + 1 } else { IDLE };
        if gate == 1 && last == 0 {
            let start = clock % HALF;
            let a = start as f64 / HALF as f64 * PI;
            println!("  delay {:2}: gate pulse {:2} clocks after the crossing, {:5.1} degrees, {:4.1} % power", delay,
                     start, start as f64 / HALF as f64 * 180.0, fraction(a) * 100.0);
        }
        last = gate;
    }
}
