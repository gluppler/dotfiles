// Two hazards at a chip's pins. Static: the human body model discharges 100 pF through 1.5 kohm into a pin,
// a peak of V / (R + r) decaying with tau = (R + r) C; the on-chip clamp, of resistance r, carries it and
// absorbs about I^2 r tau / 2. Ground bounce: an output charging C through V in a rise time tr draws a current
// whose slope is at least 4 C V / tr^2, and N outputs switching together through a ground path of
// inductance L lift the chip's ground by L N di/dt.
fn main() {
    let (c, r): (f64, f64) = (100e-12, 1500.0);
    for clamp in [1.0f64, 4.0] {
        for volts in [2000.0f64, 4000.0, 8000.0] {
            let ip = volts / (r + clamp);
            let tau = (r + clamp) * c;
            println!("HBM {:.0} kV, clamp {:.0} ohm: peak {:.2} A, tau {:.0} ns, pin {:.1} V past the rail, {:.2} uJ in the clamp",
                     volts / 1000.0, clamp, ip, tau * 1e9, ip * clamp, ip * ip * clamp * tau / 2.0 * 1e6);
        }
    }
    let (cl, v): (f64, f64) = (15e-12, 3.3);
    println!("ground bounce, outputs into 15 pF at 3.3 V; logic LOW is guaranteed only below 0.8 V");
    let cases: [(&str, f64, f64, f64); 4] = [("QFP, 4 ground pins of 5 nH", 4.0, 5e-9, 2e-9),
                                             ("QFN, 6 ground pins of 1.5 nH", 6.0, 1.5e-9, 2e-9),
                                             ("BGA, 16 ground balls of 0.8 nH", 16.0, 0.8e-9, 2e-9),
                                             ("QFP with edges slowed to 4 ns", 4.0, 5e-9, 4e-9)];
    for &(name, pins, lpin, tr) in cases.iter() {
        let didt = 4.0 * cl * v / (tr * tr);
        let mut row = format!("  {:<31}", name);
        for n in [8, 16, 32] {
            row += &format!("{:4} out {:5.2} V", n, lpin / pins * n as f64 * didt);
        }
        println!("{}", row);
    }
}
