// A lookup table is a tiny memory: a 4-input LUT holds 16 bits, and the inputs a3 a2 a1 a0 choose one of them,
// so it makes any function of four inputs. The 16 bits, its INIT value, are the function's truth table, bit i
// being the output for input i. A wider function needs a tree of LUTs: an n-input AND needs
// ceil((n - 1) / 3) of them, since each LUT4 merges four signals into one. The Verilog module lut4 is the
// hardware: a 16-to-1 multiplexer reading the INIT bits.
fn func(k: usize, a: u32) -> u32 {
    match k {
        0 => if a == 15 { 1 } else { 0 },
        1 => (a ^ a >> 1 ^ a >> 2 ^ a >> 3) & 1,
        2 => if (a & 1) + (a >> 1 & 1) + (a >> 2 & 1) >= 2 { 1 } else { 0 },
        _ => if a >> 2 & 1 == 1 { a >> 1 & 1 } else { a & 1 },
    }
}

fn main() {
    let names = ["AND4", "XOR4", "MAJ3", "MUX2"];
    let mut inits = [0u32; 4];
    for (k, name) in names.iter().enumerate() {
        let mut init = 0u32;
        for a in 0..16 {
            init |= func(k, a) << a;
        }
        inits[k] = init;
        println!("{}: INIT 16'h{:04x}", name, init);
    }
    println!("a3a2a1a0  AND4 XOR4 MAJ3 MUX2");
    for a in 0..16u32 {
        let mut row = format!("  {}{}{}{}   ", a >> 3 & 1, a >> 2 & 1, a >> 1 & 1, a & 1);
        for init in inits {
            row += &format!("{:5}", init >> a & 1);
        }
        println!("{}", row);
    }
    for n in [4, 8, 16, 32, 64] {
        println!("LUT4s for an AND of {} inputs: {}", n, (n - 1 + 2) / 3);
    }
}
