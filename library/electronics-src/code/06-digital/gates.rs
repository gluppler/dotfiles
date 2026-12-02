//! Every two-input gate's truth table, Boolean identities checked on every input,
//! and NOT, AND, OR and XOR built from NAND gates alone.

fn nand(a: u8, b: u8) -> u8 {
    1 - (a & b)
}

type Rule = fn(u8, u8, u8) -> bool;

fn main() {
    println!("A B  AND OR XOR NAND NOR XNOR");
    for a in 0..=1u8 {
        for b in 0..=1u8 {
            println!(
                "{a} {b}   {}   {}   {}    {}    {}    {}",
                a & b,
                a | b,
                a ^ b,
                nand(a, b),
                1 - (a | b),
                1 - (a ^ b)
            );
        }
    }
    let identities: [(&str, Rule); 10] = [
        ("A + 0 = A", |a, _, _| (a | 0) == a),
        ("A . 1 = A", |a, _, _| (a & 1) == a),
        ("A + not A = 1", |a, _, _| (a | (1 - a)) == 1),
        ("A . not A = 0", |a, _, _| (a & (1 - a)) == 0),
        ("A + A = A", |a, _, _| (a | a) == a),
        ("A + A B = A", |a, b, _| (a | (a & b)) == a),
        ("A + not A B = A + B", |a, b, _| (a | ((1 - a) & b)) == (a | b)),
        ("A (B + C) = A B + A C", |a, b, c| (a & (b | c)) == ((a & b) | (a & c))),
        ("not (A B) = not A + not B", |a, b, _| 1 - (a & b) == ((1 - a) | (1 - b))),
        ("not (A + B) = not A . not B", |a, b, _| 1 - (a | b) == ((1 - a) & (1 - b))),
    ];
    for (name, rule) in identities {
        let holds = (0..8u8).filter(|k| rule(k >> 2 & 1, k >> 1 & 1, k & 1)).count();
        println!("holds for {holds} of 8 inputs: {name}");
    }
    // NAND alone: NOT is a NAND with its inputs joined; the rest follow.
    let mut matches = [0; 4];
    for k in 0..4u8 {
        let (a, b) = (k >> 1 & 1, k & 1);
        let t = nand(a, b);
        matches[0] += (nand(a, a) == 1 - a) as u32;
        matches[1] += (nand(t, t) == a & b) as u32;
        matches[2] += (nand(nand(a, a), nand(b, b)) == a | b) as u32;
        matches[3] += (nand(nand(a, t), nand(b, t)) == a ^ b) as u32;
    }
    let names = ["NOT from 1 NAND", "AND from 2 NANDs", "OR from 3 NANDs", "XOR from 4 NANDs"];
    for (name, count) in names.iter().zip(matches) {
        println!("{name}: right on {count} of 4 inputs");
    }
}
