//! Reflection coefficient, VSWR, return loss and mismatch loss of a load.
use std::ops::{Add, Div, Sub};

/// A complex number: the standard library has none.
#[derive(Clone, Copy)]
struct C {
    re: f64,
    im: f64,
}

impl Add for C {
    type Output = C;
    fn add(self, o: C) -> C {
        C { re: self.re + o.re, im: self.im + o.im }
    }
}

impl Sub for C {
    type Output = C;
    fn sub(self, o: C) -> C {
        C { re: self.re - o.re, im: self.im - o.im }
    }
}

impl Div for C {
    type Output = C;
    fn div(self, o: C) -> C {
        let d = o.re * o.re + o.im * o.im;
        C { re: (self.re * o.re + self.im * o.im) / d, im: (self.im * o.re - self.re * o.im) / d }
    }
}

impl C {
    fn abs(self) -> f64 {
        self.re.hypot(self.im)
    }
}

/// What a load zl does to a wave arriving on a line of impedance z0.
fn reflection(zl: C, z0: f64) -> (C, f64, f64, f64) {
    let z0 = C { re: z0, im: 0.0 };
    let gamma = (zl - z0) / (zl + z0);
    let mag = gamma.abs();
    let vswr = (1.0 + mag) / (1.0 - mag);
    let return_loss = -20.0 * mag.log10();
    let mismatch_loss = -10.0 * (1.0 - mag * mag).log10();
    (gamma, vswr, return_loss, mismatch_loss)
}

fn main() {
    for (re, im) in [(75.0, 0.0), (100.0, 0.0), (30.0, -40.0), (50.0, 50.0)] {
        let zl = C { re, im };
        let (gamma, vswr, rl, ml) = reflection(zl, 50.0);
        let angle = (gamma.im + 0.0).atan2(gamma.re).to_degrees();
        let sign = if im < 0.0 { '-' } else { '+' };
        println!(
            "ZL {re:.0}{sign}{:.0}j ohm: |gamma| {:.3} at {angle:.1} deg, VSWR {vswr:.2}, \
             return loss {rl:.1} dB, mismatch loss {ml:.2} dB",
            im.abs(),
            gamma.abs()
        );
    }
}
