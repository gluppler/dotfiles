//! Four-bit two's complement: a ripple-carry adder built from full adders, negation by
//! inverting and adding 1, overflow, and how far each carry ripples.

/// S = A xor B xor C_in; C_out = A B + C_in (A xor B).
fn full_adder(a: u8, b: u8, cin: u8) -> (u8, u8) {
    (a ^ b ^ cin, (a & b) | (cin & (a ^ b)))
}

/// Add two 4-bit numbers one bit at a time. Returns the sum and every bit's carry out.
fn ripple(x: u8, y: u8) -> (u8, u8) {
    let (mut carry, mut total, mut carries) = (0, 0, 0);
    for i in 0..4 {
        let (s, c) = full_adder(x >> i & 1, y >> i & 1, carry);
        carry = c;
        total |= s << i;
        carries |= carry << i;
    }
    (total, carries)
}

/// The top bit counts as -8.
fn signed(x: u8) -> i32 {
    if x & 8 != 0 {
        x as i32 - 16
    } else {
        x as i32
    }
}

/// The most bits in a row that pass a carry on: the adder's delay, in carry delays.
fn longest_run(carries: u8) -> u32 {
    let (mut best, mut run) = (0, 0);
    for i in 0..4 {
        run = if carries >> i & 1 == 1 { run + 1 } else { 0 };
        best = best.max(run);
    }
    best
}

fn main() {
    for x in [0u8, 1, 5, 7, 8, 15] {
        let (neg, _) = ripple(!x & 15, 1); // invert every bit, then add 1 with the same adder
        println!("{x:04b}: unsigned {x:2}, signed {:2}; negated {neg:04b} = {:2}", signed(x), signed(neg));
    }
    for (x, y) in [(3u8, 4u8), (5, 3), (15, 1), (9, 12), (6, 10), (7, 9)] {
        let (s, carries) = ripple(x, y);
        let overflow = (carries >> 2 & 1) ^ (carries >> 3 & 1); // carry into the top bit differs from carry out
        println!(
            "{x:04b} + {y:04b} = {s:04b}: unsigned {x:2} + {y:2} = {s:2} carry {}, signed {:2} + {:2} = {:2} \
             overflow {overflow}, carry chain {}",
            carries >> 3 & 1,
            signed(x),
            signed(y),
            signed(s),
            longest_run(carries)
        );
    }
    for n in [4, 8, 16, 32, 64] {
        println!("{n:2}-bit ripple adder at 200 ps per carry: {:5} ps at worst", n * 200);
    }
}
