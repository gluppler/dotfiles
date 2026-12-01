//! PWM from a timer: the counter top for a frequency, the compare value for a duty cycle,
//! the average it delivers, and the RC filter that smooths it into a voltage.
use std::f64::consts::PI;

fn main() {
    let (f_clk, f_pwm, supply) = (16e6_f64, 20e3_f64, 3.3_f64);
    let top = (f_clk / f_pwm) as i32 - 1; // the counter runs from 0 to top, then starts again
    println!("{:.0} MHz clock, {:.0} kHz PWM: count 0 to {top}, {} counts a period", f_clk / 1e6, f_pwm / 1e3, top + 1);
    for duty in [0.10, 0.25, 0.50, 0.90_f64] {
        let compare = (duty * (top + 1) as f64 + 0.5) as i32;
        // One period of the timer: the pin is high while count < compare.
        let high = (0..=top).filter(|&count| count < compare).count() as i32;
        println!(
            "  D = {:2.0}%: compare {compare:3}, high for {high:3} of {} counts, average {:.3} V",
            duty * 100.0,
            top + 1,
            supply * high as f64 / (top + 1) as f64
        );
    }
    println!("an 8-bit timer with a prescaler of 64: {:.1} Hz", f_clk / (64 * 256) as f64);
    let (r, c) = (10e3, 1e-6);
    for f in [1e3, 20e3_f64] {
        // Ripple of the filtered 50% PWM, valid while RC is much longer than a period.
        println!(
            "RC filter 10k and 1 uF, cutoff {:.1} Hz: at {:2.0} kHz the ripple is about {:7.3} mV",
            1.0 / (2.0 * PI * r * c),
            f / 1e3,
            supply * 0.25 / (f * r * c) * 1e3
        );
    }
}
