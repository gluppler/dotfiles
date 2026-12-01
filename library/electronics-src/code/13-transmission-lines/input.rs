//! Impedance seen through a length of lossless line, stubs, and a quarter-wave transformer.
use std::f64::consts::PI;
use std::ops::{Add, Div, Mul, Sub};

/// A complex number: the standard library has none.
#[derive(Clone, Copy)]
struct C {
    re: f64,
    im: f64,
}

const fn c(re: f64, im: f64) -> C {
    C { re, im }
}

impl Add for C {
    type Output = C;
    fn add(self, o: C) -> C {
        c(self.re + o.re, self.im + o.im)
    }
}

impl Sub for C {
    type Output = C;
    fn sub(self, o: C) -> C {
        c(self.re - o.re, self.im - o.im)
    }
}

impl Mul for C {
    type Output = C;
    fn mul(self, o: C) -> C {
        c(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)
    }
}

impl Div for C {
    type Output = C;
    fn div(self, o: C) -> C {
        let d = o.re * o.re + o.im * o.im;
        c((self.re * o.re + self.im * o.im) / d, (self.im * o.re - self.re * o.im) / d)
    }
}

/// Looking into a line of impedance z0 and electrical length theta (radians) ending in zl.
fn z_in(zl: C, z0: f64, theta: f64) -> C {
    let t = theta.tan();
    let j = c(0.0, 1.0);
    c(z0, 0.0) * (zl + j * c(z0 * t, 0.0)) / (c(z0, 0.0) + j * zl * c(t, 0.0))
}

/// Round away the -0.0 that floating point leaves near zero.
fn tidy(x: f64) -> f64 {
    if x.abs() < 0.005 {
        0.0
    } else {
        x
    }
}

fn show(z: C) -> String {
    let (re, im) = (tidy(z.re), tidy(z.im));
    format!("{re:.1}{}{:.1}j ohm", if im < 0.0 { '-' } else { '+' }, im.abs())
}

fn main() {
    let z0 = 50.0;
    let load = c(100.0, 0.0);
    println!("100 ohm load on a 50 ohm line, seen from the other end:");
    for eighths in 1..=4 {
        println!("  {eighths}/8 wavelength: {}", show(z_in(load, z0, PI * eighths as f64 / 4.0)));
    }
    println!("short-circuited stub, 1/8 wavelength: {}", show(c(0.0, z0 * (PI / 4.0).tan())));
    println!("open-circuited stub, 1/8 wavelength: {}", show(c(0.0, -z0 / (PI / 4.0).tan())));

    let z1 = (z0 * 100.0_f64).sqrt();
    println!("quarter-wave transformer from 100 ohm to 50 ohm: {z1:.2} ohm");
    for tenths in [6, 8, 10, 12, 14] {
        let z = z_in(load, z1, PI / 2.0 * tenths as f64 / 10.0);
        let g = (z - c(z0, 0.0)) / (z + c(z0, 0.0));
        println!("  at {:.1} f0: |gamma| {:.3}", tenths as f64 / 10.0, g.re.hypot(g.im));
    }
    let gm: f64 = 0.1;
    let ratio = gm / (1.0 - gm * gm).sqrt() * 2.0 * (z0 * 100.0_f64).sqrt() / (100.0_f64 - z0).abs();
    println!("  bandwidth for |gamma| below {gm:.1}: {:.1} %", (2.0 - 4.0 / PI * ratio.acos()) * 100.0);
}
