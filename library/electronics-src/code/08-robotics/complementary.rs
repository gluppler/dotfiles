//! Tilt from an IMU at 100 Hz: an accelerometer alone, a gyro alone, and the two fused by a
//! complementary filter, on simulated readings with noise and a gyro bias.
use std::f64::consts::PI;

const DT: f64 = 0.01; // s
const ALPHA: f64 = 0.98; // the filter weight
const BIAS: f64 = 1.5; // the gyro's bias, degrees/s

struct Lcg {
    seed: u64,
}

impl Lcg {
    fn uniform(&mut self) -> f64 {
        self.seed = (self.seed * 1103515245 + 12345) % 2147483648;
        self.seed as f64 / 2147483648.0
    }

    /// Roughly normal, with a standard deviation of 1: three uniform numbers added.
    fn noise(&mut self) -> f64 {
        let mut total = self.uniform();
        total += self.uniform();
        total += self.uniform();
        (total - 1.5) * 2.0
    }
}

fn ease(t: f64, a: f64, b: f64) -> f64 {
    let u = ((t - a) / (b - a)).max(0.0).min(1.0);
    u * u * (3.0 - 2.0 * u)
}

/// The true tilt in degrees: up to 30, over to -20 and back to level.
fn tilt(t: f64) -> f64 {
    30.0 * ease(t, 1.0, 2.5) - 50.0 * ease(t, 5.0, 6.5) + 20.0 * ease(t, 8.0, 9.5)
}

fn main() {
    let mut rng = Lcg { seed: 11 };
    let (mut gyro, mut fused, mut sq_accel, mut sq_fused) = (0.0, 0.0, 0.0, 0.0);
    println!("   t  actual  accel   gyro  fused  (degrees)");
    for n in 0..=1000 {
        let t = n as f64 * DT;
        let actual = tilt(t);
        let rate = (tilt(t + DT) - actual) / DT + BIAS + 0.5 * rng.noise(); // degrees/s
        let ay = (actual * PI / 180.0).sin() + 0.05 * rng.noise(); // gravity, in g, with vibration
        let az = (actual * PI / 180.0).cos() + 0.05 * rng.noise();
        let accel = ay.atan2(az) * 180.0 / PI;
        gyro += rate * DT;
        fused = ALPHA * (fused + rate * DT) + (1.0 - ALPHA) * accel;
        sq_accel += (accel - actual) * (accel - actual);
        sq_fused += (fused - actual) * (fused - actual);
        if n % 100 == 0 {
            println!("{t:4.1} {actual:7.2} {accel:6.2} {gyro:6.2} {fused:6.2}");
        }
    }
    println!(
        "accelerometer alone: {:.2} degrees RMS off; gyro alone: drifted {:.2} degrees; fused: {:.2} degrees RMS off",
        (sq_accel / 1001.0).sqrt(),
        gyro - tilt(10.0),
        (sq_fused / 1001.0).sqrt()
    );
    println!("tau = alpha dt / (1 - alpha) = {:.3} s", ALPHA * DT / (1.0 - ALPHA));
}
