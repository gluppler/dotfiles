// Addressable LEDs: the 24 bits of one colour, green first, as the pulses on the data line;
// then frame time, refresh rate and current for strings of different lengths, and the
// brightness a supply allows.

fn main() {
    let (red, green, blue) = (255u32, 128u32, 0u32); // orange
    let grb = green << 16 | red << 8 | blue;
    let bits: String = (0..24).rev().map(|k| if grb >> k & 1 == 1 { '1' } else { '0' }).collect();
    println!(
        "orange, red {}, green {}, blue {}, sent green first: {} {} {}",
        red,
        green,
        blue,
        &bits[0..8],
        &bits[8..16],
        &bits[16..24]
    );
    let b = bits.as_bytes();
    for k in 0..2 {
        let high = if b[k] == b'1' { 0.80 } else { 0.40 }; // us: a long pulse is a 1, a short one a 0
        println!("bit {} is a {}: high {:.2} us, low {:.2} us", k, b[k] as char, high, 1.25 - high);
    }
    println!("each bit takes 1.25 us, so one LED's colour takes {:.2} us", 24.0 * 1.25);
    println!("  LEDs  frame (us)  frames/s  white  at 25%");
    for leds in [8, 60, 144, 300] {
        let frame = 30 * leds + 50; // with the 50 us reset at the end
        let amps = leds as f64 * 0.06;
        println!("{:6}  {:10.1}  {:8.0}  {:5.2} A  {:5.2} A", leds, frame as f64, 1e6 / frame as f64, amps, amps / 4.0);
    }
    println!("a 2 A supply runs 60 LEDs at no more than {:.1}% brightness on white", 2.0 / (60.0 * 0.06) * 100.0);
    println!("a 5 V LED needs {:.1} V for a 1 on its data input: 3.3 V logic is {:.1} V short", 0.7 * 5.0, 0.7 * 5.0 - 3.3);
}
