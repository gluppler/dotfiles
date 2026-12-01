// A multiplexed seven-segment display. Segments a to g of every digit are wired in parallel and each digit has
// its own common pin; the driver lights one digit at a time, fast enough that the eye sees them all. Each digit is
// lit for 1/N of the time, so for the same apparent brightness its segments need N times the average current, the
// resistor is set for that peak, and a digit's common pin carries up to eight segments' peak at once. The Verilog
// modules are the hardware: a decoder from four bits to segments, and a scanner that steps through four digits.
const SEG: [u32; 16] = [0x3F, 0x06, 0x5B, 0x4F, 0x66, 0x6D, 0x7D, 0x07, 0x7F, 0x6F, 0x77, 0x7C, 0x39, 0x5E, 0x79,
                        0x71];

fn mark(s: u32, bit: u32, c: char) -> char {
    if s & bit != 0 { c } else { ' ' }
}

fn main() {
    println!("  value   gfedcba   segments lit");
    for v in 0..16 {
        let s = SEG[v];
        let mut bits = String::new();
        for k in (0..7).rev() {
            bits.push(if s >> k & 1 == 1 { '1' } else { '0' });
        }
        let mut lit = String::new();
        for (k, c) in "abcdefg".chars().enumerate() {
            if s >> k & 1 == 1 {
                lit.push(c);
            }
        }
        println!("{:7X}{:>10}   {}", v, bits, lit);
    }
    let value: usize = 0x2026;
    let mut rows = [String::from("  "), String::from("  "), String::from("  ")];
    for d in 0..4 {
        let s = SEG[value >> (12 - 4 * d) & 15];
        rows[0] += &format!(" {}  ", mark(s, 1, '_'));
        rows[1] += &format!("{}{}{} ", mark(s, 32, '|'), mark(s, 64, '_'), mark(s, 2, '|'));
        rows[2] += &format!("{}{}{} ", mark(s, 16, '|'), mark(s, 8, '_'), mark(s, 4, '|'));
    }
    println!("the scanner showing {:04X}:", value);
    for row in &rows {
        println!("{}", row);
    }
    println!("scanned at 100 Hz, 1.5 mA average a segment, 5 V, red LEDs of 2.0 V, 0.5 V lost in the drivers");
    println!("  digits   on-time ms   peak mA   resistor ohm   common pin mA");
    for n in [1, 2, 4, 8] {
        let peak = 1.5 * n as f64;
        println!("{:8}{:13.2}{:10.1}{:15.0}{:16.0}", n, 10.0 / n as f64, peak, 2.5 / (peak / 1000.0), 8.0 * peak);
    }
}
