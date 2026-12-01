// Where a return current flows, in a model of two paths through the ground plane: straight
// back across the plane, with less resistance but a large loop, or right under the track, a
// longer way round but the smallest loop. The current divides by the impedance of each,
// Z = R + j 2 pi f L, so resistance rules at low frequency and inductance at high.
use std::f64::consts::PI;

fn main() {
    let (ra, la): (f64, f64) = (0.8e-3, 20e-9); // straight across: ohms and henries
    let (rb, lb): (f64, f64) = (2.0e-3, 1e-9); // under the track
    println!("     frequency  share under the track");
    for f in [0.0, 1e3, 1e4, 3e4, 1e5, 1e6, 1e7, 1e8] {
        let w = 2.0 * PI * f;
        // I_b / I = Z_a / (Z_a + Z_b), as magnitudes
        let za = (ra * ra + (w * la) * (w * la)).sqrt();
        let total = ((ra + rb) * (ra + rb) + (w * (la + lb)) * (w * (la + lb))).sqrt();
        println!("{:14.0} Hz  {:5.1}%", f, za / total * 100.0);
    }
    let crossover = ((rb * rb - ra * ra) / (la * la - lb * lb)).sqrt() / (2.0 * PI);
    println!("the two paths carry equal shares at {:.2} kHz, where |Z_a| = |Z_b|", crossover / 1e3);
    println!("well above it the shares go as the inductances: {:.1}% under the track", la / (la + lb) * 100.0);
}
