// A real inductor: its inductance, the resistance of its wire in series, and the capacitance between
// its turns across both, Z = (R + j w L) / (1 - w^2 L C + j w R C). Below its self-resonant frequency
// f0 = 1 / (2 pi sqrt(L C)) it acts as an inductor; above, as a capacitor. Q = w L / R says how little
// it loses, with R the resistance at the working frequency, which skin effect and core loss make far
// larger than the DC resistance. Current crowds to the surface of a wire within a skin depth
// d = sqrt(rho / (pi f mu)), so only an outer ring of a thick wire carries it, and its resistance rises.

fn main() {
    let pi = std::f64::consts::PI;
    // name, L, DC resistance, resistance where it is used, that frequency, capacitance across it
    let parts: [(&str, f64, f64, f64, f64, f64); 3] = [("100 nH wirewound chip", 100e-9, 0.08, 0.6, 1e8, 0.05e-12),
                                                      ("10 uH shielded power", 10e-6, 0.025, 1.8, 1e6, 4e-12),
                                                      ("1 mH drum", 1e-3, 2.5, 2.5, 1e4, 8e-12)];
    println!("part                    f0 MHz   Q where used      |Z| at 100 kHz   1 MHz      10 MHz    100 MHz");
    for (name, ell, r, rac, fuse, c) in parts {
        let f0 = 1.0 / (2.0 * pi * (ell * c).sqrt());
        let mut row = format!("{:22} {:8.2} {:6.1} at {:5.2} MHz", name, f0 / 1e6, 2.0 * pi * fuse * ell / rac, fuse / 1e6);
        for fq in [1e5f64, 1e6, 1e7, 1e8] {
            let w = 2.0 * pi * fq;
            let (nr, ni, dr, di) = (r, w * ell, 1.0 - w * w * ell * c, w * r * c);
            let kind = if ni * dr - nr * di > 0.0 { "L" } else { "C" };
            row += &format!(" {:10.2}{}", nr.hypot(ni) / dr.hypot(di), kind);
        }
        println!("{}", row);
    }
    let (rho, mu0): (f64, f64) = (1.72e-8, 4e-7 * pi); // copper, ohm m; H/m
    let radius = 0.5e-3f64; // a 1 mm wire
    println!("copper skin depth, and the resistance of 1 mm wire against its DC value:");
    for fq in [50.0f64, 1e4, 1e5, 1e6, 1e7, 1e8] {
        let depth = (rho / (pi * fq * mu0)).sqrt();
        let inner = (radius - depth).max(0.0);
        let ratio = radius * radius / (radius * radius - inner * inner);
        println!("  {:11.0} Hz: {:8.2} um, x{:6.2}", fq, depth * 1e6, ratio);
    }
}
