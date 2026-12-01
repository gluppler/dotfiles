//! Servo pulses from a timer; stepper step angle and speed; the half-step coil sequence,
//! forwards and in full steps backwards; and microstepping currents.
use std::f64::consts::PI;

const HALF: [u8; 8] = [0b1000, 0b1100, 0b0100, 0b0110, 0b0010, 0b0011, 0b0001, 0b1001]; // coils A B /A /B

/// Rounding can leave a remainder such as -1e-16 where the answer is zero; show it as zero.
fn tidy(x: f64) -> f64 {
    if x.abs() < 1e-9 {
        0.0
    } else {
        x
    }
}

fn main() {
    println!("servo: a 1 MHz timer counting to 20000 gives the 20 ms period");
    for width in [1000, 1250, 1500, 1750, 2000] {
        // microseconds
        println!(
            "  compare {width}: a {:.3} ms pulse, about {:5.1} degrees",
            width as f64 / 1000.0,
            (width - 1500) as f64 * 90.0 / 1000.0
        );
    }
    let steps = 200;
    println!("stepper: {steps} steps a revolution, {:.1} degrees a step", 360.0 / steps as f64);
    for (f_step, m) in [(200, 1), (1000, 1), (1000, 16), (6400, 16)] {
        println!("  {f_step:4} steps/s, m = {m:2} microsteps: {:6.2} rpm", 60.0 * f_step as f64 / (steps * m) as f64);
    }
    for (k, coils) in HALF.iter().enumerate() {
        println!("half step {k}: A B /A /B = {coils:04b}, {}", if k % 2 == 1 { "two coils" } else { "one coil" });
    }
    let mut phase = 1;
    let mut words = Vec::new();
    for _ in 0..4 {
        phase = (phase + 6) % 8; // back two half steps: full steps skip the one-coil states
        words.push(format!("{:04b}", HALF[phase]));
    }
    println!("full steps backwards from 1100: {}", words.join(" "));
    for k in 0..=8 {
        // eighth steps from one full step to the next: 0 to 90 electrical degrees
        let angle = k as f64 * 90.0 / 8.0;
        let (ia, ib) = ((angle * PI / 180.0).cos(), (angle * PI / 180.0).sin()); // at 1 A
        println!(
            "  microstep {k}: theta_e {angle:5.2}, I_A {:.4} A, I_B {ib:.4} A, |I| {:.4} A",
            tidy(ia),
            (ia * ia + ib * ib).sqrt()
        );
    }
}
