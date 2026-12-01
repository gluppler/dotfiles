//! A 2:1 multiplexer from gates, a 4:1 multiplexer from three of them, and a 2-to-4 decoder.

/// Y = not S . D0 + S . D1
fn mux2(s: u8, d0: u8, d1: u8) -> u8 {
    ((1 - s) & d0) | (s & d1)
}

/// Two 2:1 multiplexers pick within each pair; a third picks the pair.
fn mux4(s1: u8, s0: u8, d: u8) -> u8 {
    let low = mux2(s0, d & 1, d >> 1 & 1);
    let high = mux2(s0, d >> 2 & 1, d >> 3 & 1);
    mux2(s1, low, high)
}

/// Exactly one output high: Y3 Y2 Y1 Y0 as a 4-bit number.
fn decoder(a1: u8, a0: u8) -> u8 {
    (a1 & a0) << 3 | (a1 & (1 - a0)) << 2 | ((1 - a1) & a0) << 1 | ((1 - a1) & (1 - a0))
}

fn main() {
    println!("S D0 D1  Y");
    for k in 0..8u8 {
        let (s, d0, d1) = (k >> 2 & 1, k >> 1 & 1, k & 1);
        println!("{s}  {d0}  {d1}  {}", mux2(s, d0, d1));
    }
    let d = 0b1011u8;
    for sel in 0..4u8 {
        println!("4:1 with D3..D0 = {d:04b}, select {sel:02b}: Y = {}", mux4(sel >> 1, sel & 1, d));
    }
    for a in 0..4u8 {
        println!("decoder input {a:02b}: Y3..Y0 = {:04b}", decoder(a >> 1, a & 1));
    }
}
