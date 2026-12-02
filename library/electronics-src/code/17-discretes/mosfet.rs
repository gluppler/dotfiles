// A MOSFET's on-resistance rises with temperature, here by 0.6 % per C, so its loss heats it, which
// raises the loss: TJ = TA + thJA I^2 R25 (1 + a (TJ - 25)). Solved for TJ, this settles if
// thJA I^2 R25 a < 1 and runs away otherwise. An inductive load switched off with nothing to clamp it
// drives the MOSFET into avalanche, which it survives only up to its rated energy:
// E = L I^2 / 2 x VBR / (VBR - VDD), more than the energy the inductor held.

fn main() {
    let (ta, amps, a): (f64, f64, f64) = (50.0, 10.0, 0.006);
    println!("10 A held on in 50 C air:");
    let parts: [(&str, f64, f64); 4] = [("4 mOhm, 40 C/W ", 0.004, 40.0), ("10 mOhm, 40 C/W", 0.010, 40.0),
                                        ("20 mOhm, 40 C/W", 0.020, 40.0), ("25 mOhm, 70 C/W", 0.025, 70.0)];
    for (name, r25, ja) in parts {
        let k = ja * amps * amps * r25;
        let den = 1.0 - k * a;
        if den <= 0.0 {
            println!("  {}: runs away; every degree adds more than a degree", name);
            continue;
        }
        let tj = (ta + k * (1.0 - 25.0 * a)) / den;
        let r = r25 * (1.0 + a * (tj - 25.0));
        println!("  {}: junction {:6.1} C, R {:5.2} mOhm, {:5.2} W{}", name, tj, r * 1000.0, amps * amps * r,
                 if tj > 150.0 { ", over the 150 C limit" } else { "" });
    }
    let (ell, i, vbr, vdd): (f64, f64, f64, f64) = (1e-3, 5.0, 60.0, 24.0);
    let stored = ell * i * i / 2.0;
    println!("1 mH carrying 5 A, switched off from 24 V with no clamp, VBR 60 V: the inductor held {:.1} mJ, the MOSFET \
              takes {:.1} mJ", stored * 1000.0, stored * vbr / (vbr - vdd) * 1000.0);
}
