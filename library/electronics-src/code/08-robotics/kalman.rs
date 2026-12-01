//! A one-variable Kalman filter on noisy readings of a slowly drifting value, as in the
//! figure: the estimate, its variance and gain, the gain it settles to, and a larger Q.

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

/// The estimate, its variance and the gain after each reading.
fn kalman(readings: &[f64], q: f64, r: f64) -> Vec<(f64, f64, f64)> {
    let (mut x, mut p) = (0.0, 1000.0);
    let mut out = Vec::new();
    for &z in readings {
        p += q; // predict: the value may have drifted
        let k = p / (p + r); // gain: how far to trust the new reading
        x += k * (z - x); // update: move towards it
        p *= 1.0 - k; // and become more certain
        out.push((x, p, k));
    }
    out
}

fn main() {
    let mut rng = Lcg { seed: 5 };
    let (mut truth, mut readings) = (Vec::new(), Vec::new());
    for n in 0..120 {
        truth.push(20.0 + 0.02 * n as f64);
        readings.push(truth[n] + rng.noise());
    }
    let (slow, fast) = (kalman(&readings, 0.01, 1.0), kalman(&readings, 0.1, 1.0));
    // With R = 1, P after each update equals K, so the table shows the spread sqrt(P) instead.
    println!("                     Q = 0.01                   Q = 0.1");
    println!("  n  truth reading   estimate  sqrt P       K   estimate  sqrt P       K");
    for n in [0, 1, 2, 4, 9, 19, 39, 79, 119] {
        println!(
            "{n:3} {:6.2} {:7.2}   {:8.3} {:7.3} {:7.4}   {:8.3} {:7.3} {:7.4}",
            truth[n],
            readings[n],
            slow[n].0,
            slow[n].1.sqrt(),
            slow[n].2,
            fast[n].0,
            fast[n].1.sqrt(),
            fast[n].2
        );
    }
    let mut raw = 0.0;
    for n in 60..120 {
        raw += (readings[n] - truth[n]) * (readings[n] - truth[n]);
    }
    println!("readings: {:.3} RMS off over the last 60", (raw / 60.0).sqrt());
    for (q, results) in [(0.01_f64, &slow), (0.1, &fast)] {
        let pm = (q + (q * q + 4.0 * q * 1.0).sqrt()) / 2.0; // P^- once settled, from P^- = P^- R / (P^- + R) + Q
        let mut error = 0.0;
        for n in 60..120 {
            error += (results[n].0 - truth[n]) * (results[n].0 - truth[n]);
        }
        println!(
            "Q = {q:.2}: K settles to {:.4}, and (Q + sqrt(Q^2 + 4 Q R)) / 2 = P^- gives {:.4}; {:.3} RMS off over the \
             last 60",
            results[119].2,
            pm / (pm + 1.0),
            (error / 60.0).sqrt()
        );
    }
}
