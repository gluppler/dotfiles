// A ferrite bead: a lossy inductor. Below a few megahertz it is a small inductance; higher up the
// ferrite's losses make it a resistance, which turns noise into heat. A model: L, R and C in parallel,
// in series with the resistance of the conductor, gives |Z| = sqrt(R_s^2 + X^2) as datasheets plot it.
// Between a source Zs and a load Zl it attenuates by IL = 20 log10 |Zs + Zl + Zb| / |Zs + Zl|. Direct
// current saturates the ferrite and lowers its impedance. The model's numbers are illustrative.

const PI: f64 = std::f64::consts::PI;
const RDC: f64 = 0.15; // ohm
const ELL0: f64 = 1.5e-6; // H
const RP: f64 = 800.0; // ohm
const CP: f64 = 0.25e-12; // F

/// Series resistance and reactance of the bead at fq with a direct current through it.
fn bead(fq: f64, amps: f64) -> (f64, f64) {
    let w = 2.0 * PI * fq;
    let ell = ELL0 / (1.0 + amps / 0.3);
    let (g, b) = (1.0 / RP, w * CP - 1.0 / (w * ell)); // admittance of the parallel L, R and C
    let mag = g * g + b * b;
    (RDC + g / mag, -b / mag)
}

fn main() {
    println!("    MHz        R        X      |Z|   |Z| at 0.5 A   loss in 50 ohm   on a 0.1 ohm supply");
    for fq in [1e6f64, 10e6, 30e6, 100e6, 300e6, 1e9] {
        let (r, x) = bead(fq, 0.0);
        let (r5, x5) = bead(fq, 0.5);
        let signal = 20.0 * ((100.0 + r).hypot(x) / 100.0).log10();
        let supply = 20.0 * ((0.1 + r).hypot(x) / 0.1).log10();
        println!("{:7.0} {:8.1} {:8.1} {:8.1} {:11.1} {:13.1} dB {:15.1} dB", fq / 1e6, r, x, r.hypot(x), r5.hypot(x5),
                 signal, supply);
    }
    let (c, esr): (f64, f64) = (10e-6, 0.010); // the capacitor after the bead
    let f0 = 1.0 / (2.0 * PI * (ELL0 * c).sqrt());
    let gain = (ELL0 / c).sqrt() / (RDC + esr);
    println!("bead with 10 uF after it: resonates at {:.1} kHz and there gains x{:.2} ({:.1} dB) instead of filtering",
             f0 / 1e3, gain, 20.0 * gain.log10());
    let extra = 2.0 * (ELL0 / c).sqrt() - RDC - esr;
    println!("about {:.2} ohm more in series, or a lossy capacitor, brings Q down to 0.5 and the peak goes", extra);
}
