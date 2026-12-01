// Potentiometers. A linear pot loaded by R_L gives x / (1 + x (1 - x) R_pot / R_L) of its input
// instead of x. An audio (A) taper follows r(x) = (81^x - 1) / 80, a tenth at half travel. A digital
// pot is a counter driving switches along a string of resistors: here an 8-bit one with an up/down
// interface, starting at mid-scale and stopping at its ends, 10 kohm end to end, 75 ohm of wiper.

fn main() {
    let rp = 10e3;
    for rl in [10e3, 100e3] {
        println!("10 kohm linear pot into {:.0} kohm:", rl / 1e3);
        for x in [0.25, 0.5, 0.75] {
            let out = x / (1.0 + x * (1.0 - x) * rp / rl);
            println!("  at {:.2} of its travel: {:.4} of the input instead of {:.4}, {:.1}%", x, out, x, (out - x) / x * 100.0);
        }
    }
    println!("audio taper, r(x) = (81^x - 1) / 80:");
    for k in 0..5 {
        let x = k as f64 / 4.0;
        let r = (81f64.powf(x) - 1.0) / 80.0;
        if r == 0.0 {
            println!("  at {:.2} of its travel: 0, off", x);
        } else {
            println!("  at {:.2} of its travel: {:.4} of the input, {:.2} dB", x, r, 20.0 * r.log10());
        }
    }
    let (ends, wiper) = (10e3, 75.0);
    let steps = 256;
    let mut code = steps / 2;
    println!("digital pot, {} steps: from reset the code is {}", steps, code);
    for (up, count) in [(false, 74), (true, 10), (true, 250), (false, 300), (true, 128)] {
        for _ in 0..count {
            if up && code < steps - 1 {
                code += 1;
            } else if !up && code > 0 {
                code -= 1;
            }
        }
        let word = if up { "up" } else { "down" };
        println!("  {:<4} {:3} pulses: code {:3}, wiper to B {:8.1} ohm, wiper to A {:8.1} ohm", word, count, code,
                 code as f64 / steps as f64 * ends + wiper, (steps - code) as f64 / steps as f64 * ends + wiper);
    }
}
