//! Inverting, non-inverting, summing and difference amplifiers, with ideal op-amps.

/// Rounding can leave a remainder such as -2e-15 where the answer is zero; show it as zero.
fn tidy(x: f64) -> f64 {
    if x.abs() < 1e-9 {
        0.0
    } else {
        x
    }
}

fn inverting(v: f64, rf: f64, rin: f64) -> f64 {
    -rf / rin * v
}

fn noninverting(v: f64, rf: f64, rg: f64) -> f64 {
    (1.0 + rf / rg) * v
}

fn difference(v1: f64, v2: f64, r1: f64, r2: f64) -> f64 {
    r2 / r1 * (v2 - v1)
}

fn main() {
    println!(
        "inverting, 100k over 10k: gain {:.1}, 0.25 V in gives {:.2} V, input impedance 10k",
        inverting(1.0, 100e3, 10e3),
        inverting(0.25, 100e3, 10e3)
    );
    println!(
        "non-inverting, 90k over 10k: gain {:.1}; the follower: gain {:.1}",
        noninverting(1.0, 90e3, 10e3),
        noninverting(1.0, 0.0, 10e3)
    );
    // A 4-bit DAC: bit 3 through R, bit 2 through 2R, bit 1 through 4R, bit 0 through 8R, summed into R_f.
    let (r, rf, high) = (10e3_f64, 5e3_f64, 3.3_f64);
    for code in [0u32, 1, 2, 3, 8, 15] {
        let mut total = 0.0;
        for bit in 0..4 {
            if (code >> bit) & 1 == 1 {
                total += high / (r * (1u32 << (3 - bit)) as f64);
            }
        }
        println!("DAC code {code:2} ({code:04b}): {:7.4} V", tidy(-rf * total));
    }
    for amps in [0.5, 1.0, 2.0_f64] {
        let v2 = amps * 0.1; // across a 0.1 ohm shunt to ground
        println!("{amps:.1} A through 0.1 ohm, gain 100k / 10k: {:.3} V", difference(0.0, v2, 10e3, 100e3));
    }
    println!(
        "the same shunt on a 12 V rail, inputs 12.000 and 12.100 V: {:.3} V",
        difference(12.0, 12.1, 10e3, 100e3)
    );
}
