// A common-mode choke: two windings on one core, wound so that the outgoing and returning currents of
// a signal or supply drive opposite fluxes, which cancel, while noise flowing out on both wires
// together drives the same flux in both. With inductance L per winding and mutual inductance M = k L,
// common-mode current, shared by the two windings in parallel, meets j w (L + M) / 2, while the wanted
// current, passing through both in series, meets only j w 2 (L - M), the leakage inductance. The
// capacitance across each winding limits it at high frequency. The 25 ohm load is the pair of 50 ohm
// line networks of a conducted-emission test, in parallel.

fn main() {
    let pi = std::f64::consts::PI;
    let (ell, k, cw): (f64, f64, f64) = (2e-3, 0.998, 4e-12); // H per winding, coupling, F across each winding
    let m = k * ell;
    let (cm, dm) = ((ell + m) / 2.0, 2.0 * (ell - m));
    let f0 = 1.0 / (2.0 * pi * (cm * 2.0 * cw).sqrt());
    println!("2 mH a winding, coupling {:.3}: common mode (L + M) / 2 = {:.3} mH, differential 2 (L - M) = {:.1} uH, \
              resonance with 4 pF a winding at {:.2} MHz", k, cm * 1e3, dm * 1e6, f0 / 1e6);
    println!("     MHz   common mode |Z|   attenuation into 25 ohm   differential |Z|");
    for fq in [0.15f64, 0.5, 1.0, 3.0, 10.0, 30.0] {
        let w = 2.0 * pi * fq * 1e6;
        let zc = w * cm / (1.0 - w * w * cm * 2.0 * cw).abs(); // both windings in parallel, with both capacitances
        let zd = w * dm;
        let loss = 20.0 * (25.0f64.hypot(zc) / 25.0).log10();
        println!("{:8.2} {:15.0} ohm {:18.1} dB {:17.2} ohm", fq, zc, loss, zd);
    }
    let (amps, turns): (f64, i32) = (3.0, 20);
    println!("{:.0} A out on one wire and back on the other: the core sees {} x ({:.0} - {:.0}) = 0 ampere-turns, so the \
              load current cannot saturate it", amps, turns, amps, amps);
    println!("a 10 mA common-mode current sees all {:.1} ampere-turns", turns as f64 * 0.010);
}
