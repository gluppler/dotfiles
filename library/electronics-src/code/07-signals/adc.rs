//! ADC steps and codes, and the quantisation noise of an ideal converter measured on a sine.
use std::f64::consts::PI;

fn main() {
    let vref = 3.3;
    for bits in [8, 10, 12, 16] {
        let lsb = vref / (1 << bits) as f64;
        println!(
            "{bits:2} bits: {:5} steps, LSB {:8.4} mV, ideal SNR {:5.1} dB",
            1 << bits,
            lsb * 1e3,
            6.02 * bits as f64 + 1.76
        );
    }
    let lsb = vref / 4096.0;
    for vin in [0.0, 1.0, 1.65, 3.2995_f64] {
        let code = (vin / lsb + 0.5).floor() as i32;
        println!("12 bits, {vin:.4} V in: code {code:4}, reading back {:.4} V", code as f64 * lsb);
    }
    for bits in [4, 8, 12] {
        // Quantise a full-scale sine, then compare the error's power with the signal's.
        let top = (1 << bits) - 1;
        let (mut signal, mut noise) = (0.0, 0.0);
        for n in 0..10000 {
            let x = ((2.0 * PI * 0.0123456789 * n as f64).sin() + 1.0) / 2.0 * top as f64;
            let error = (x + 0.5).floor() - x;
            let centred = x - top as f64 / 2.0;
            signal += centred * centred;
            noise += error * error;
        }
        println!(
            "{bits:2} bits on a sine: measured SNR {:5.1} dB, 6.02 N + 1.76 = {:5.1} dB",
            10.0 * f64::log10(signal / noise),
            6.02 * bits as f64 + 1.76
        );
    }
}
