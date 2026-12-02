//! Smoothing noisy readings: an 8-sample moving average and an exponential moving average
//! with alpha = 1/8, both in integers as firmware does them.
use std::f64::consts::PI;

fn main() {
    let mut seed: u64 = 1;
    let (mut ring, mut total) = ([1000i64; 8], 8000i64); // both start settled at the resting level, 1000
    let mut avg8 = 8 * 1000i64; // eight times the exponential average
    let mut errors = [0i64; 3];
    println!(" n   raw  mean8   ema8");
    for n in 0..48usize {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        let x = if n < 16 { 1000 } else { 2000 } + ((seed >> 16) % 129) as i64 - 64; // a step, plus noise
        total += x - ring[n % 8]; // a running sum: add the newest, drop the oldest
        ring[n % 8] = x;
        let mean = total >> 3;
        avg8 += x - (avg8 >> 3); // y += (x - y) / 8, kept scaled up by 8 so no step is lost
        let ema = avg8 >> 3;
        if n % 4 == 3 {
            println!("{n:2}  {x:4}   {mean:4}   {ema:4}");
        }
        if n >= 32 {
            for (k, v) in [x, mean, ema].iter().enumerate() {
                errors[k] += (v - 2000) * (v - 2000);
            }
        }
    }
    let rms = |e: i64| (e as f64 / 16.0).sqrt();
    println!(
        "RMS error over the last 16 readings: raw {:.1}, moving average {:.1}, exponential {:.1}",
        rms(errors[0]),
        rms(errors[1]),
        rms(errors[2])
    );
    let dt = 1e-3;
    println!(
        "alpha = dt / (RC + dt) = 1/8 is RC = 7 dt: at 1 kHz sampling, {:.0} ms, a cutoff of {:.1} Hz",
        7.0 * dt * 1e3,
        1.0 / (2.0 * PI * 7.0 * dt)
    );
}
