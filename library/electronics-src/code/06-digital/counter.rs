//! A binary counter as a frequency divider, timed the way a logic analyser would,
//! and a shift register taking in a byte one bit per clock.

fn main() {
    let period = 62.5; // ns: a 16 MHz clock
    let (mut count, mut first, mut second) = (0u32, [-1.0_f64; 8], [-1.0_f64; 8]);
    for k in 1..=512 {
        // clock edges at k * period
        let last = count;
        count = (count + 1) % 256;
        for bit in 0..8 {
            if last >> bit & 1 == 0 && count >> bit & 1 == 1 {
                // this output rose
                if first[bit] < 0.0 {
                    first[bit] = k as f64 * period;
                } else if second[bit] < 0.0 {
                    second[bit] = k as f64 * period;
                }
            }
        }
    }
    for bit in 0..8 {
        println!(
            "Q{bit}: measured {:8.3} kHz, f_clk / 2^{} = {:8.3} kHz",
            1e6 / (second[bit] - first[bit]),
            bit + 1,
            16e6 / (1u32 << (bit + 1)) as f64 / 1e3
        );
    }
    let (mut shift, byte) = (0u32, 0b10110010u32);
    for k in 0..8 {
        let input = byte >> (7 - k) & 1; // most significant bit first
        shift = (shift << 1 | input) & 255;
        println!("clock {}: in {input}, outputs {shift:08b}", k + 1);
    }
}
