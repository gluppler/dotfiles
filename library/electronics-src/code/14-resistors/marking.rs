// Reading resistor markings: colour bands, four or five of them with the last for tolerance; the
// three- and four-digit codes on chip resistors, with R standing for the decimal point; and the
// EIA-96 code, two digits for an E96 value and a letter for the multiplier.

const COLOURS: [&str; 10] = ["black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "grey", "white"];
const TOLERANCES: [(&str, f64); 8] =
    [("brown", 1.0), ("red", 2.0), ("green", 0.5), ("blue", 0.25), ("violet", 0.1), ("grey", 0.05), ("gold", 5.0), ("silver", 10.0)];
const LETTERS: [(char, i32); 12] =
    [('Z', -3), ('Y', -2), ('R', -2), ('X', -1), ('S', -1), ('A', 0), ('B', 1), ('H', 1), ('C', 2), ('D', 3), ('E', 4), ('F', 5)];

// n times 10 to the e, multiplying or dividing by an exact power of ten.
fn scaled(n: f64, e: i32) -> f64 {
    let mut p = 1.0;
    for _ in 0..e.abs() {
        p = p * 10.0;
    }
    if e >= 0 { n * p } else { n / p }
}

// A resistance in ohm, kohm, Mohm or mohm to three significant figures.
fn show(v: f64) -> String {
    if v == 0.0 {
        return "0 ohm".to_string();
    }
    let (x, unit) = if v >= 1e6 {
        (v / 1e6, "Mohm")
    } else if v >= 1e3 {
        (v / 1e3, "kohm")
    } else if v >= 1.0 {
        (v, "ohm")
    } else {
        (v * 1e3, "mohm")
    };
    if x >= 100.0 {
        format!("{:.0} {}", x, unit)
    } else if x >= 10.0 {
        format!("{:.1} {}", x, unit)
    } else {
        format!("{:.2} {}", x, unit)
    }
}

// A tolerance with no trailing zeros: 5, 0.5 or 0.25.
fn percent(t: f64) -> String {
    if t == t.floor() {
        format!("{:.0}", t)
    } else if t * 10.0 == (t * 10.0).floor() {
        format!("{:.1}", t)
    } else {
        format!("{:.2}", t)
    }
}

fn main() {
    let sets: [&[&str]; 5] = [
        &["brown", "black", "orange", "gold"],
        &["red", "red", "gold", "gold"],
        &["blue", "grey", "red", "silver"],
        &["orange", "orange", "black", "brown", "brown"],
        &["green", "blue", "black", "black", "brown"],
    ];
    for bands in sets {
        let count = bands.len();
        let mut n = 0;
        for name in &bands[..count - 2] {
            n = n * 10 + COLOURS.iter().position(|c| c == name).unwrap() as i32;
        }
        let m = bands[count - 2];
        let e = match COLOURS.iter().position(|c| *c == m) {
            Some(i) => i as i32,
            None => if m == "gold" { -1 } else { -2 },
        };
        let v = scaled(n as f64, e);
        let t = TOLERANCES.iter().find(|(name, _)| *name == bands[count - 1]).unwrap().1;
        println!("{}: {} +/-{}%, so {} to {}", bands.join(" "), show(v), percent(t), show(v * (1.0 - t / 100.0)),
                 show(v * (1.0 + t / 100.0)));
    }
    for code in ["103", "472", "1002", "2490", "4R7", "R010", "000", "01C", "68X", "44D"] {
        let chars: Vec<char> = code.chars().collect();
        let len = chars.len();
        let last = chars[len - 1];
        if let Some(point) = chars[..len - 1].iter().position(|&c| c == 'R') {
            let mut n = 0;
            for &c in chars.iter().filter(|&&c| c != 'R') {
                n = n * 10 + c.to_digit(10).unwrap() as i32;
            }
            println!("{}: R marks the point: {}", code, show(scaled(n as f64, -((len - 1 - point) as i32))));
        } else if last.is_ascii_alphabetic() {
            let index = (chars[0].to_digit(10).unwrap() * 10 + chars[1].to_digit(10).unwrap()) as i32;
            let e = LETTERS.iter().find(|(l, _)| *l == last).unwrap().1;
            let value = (100.0 * 10f64.powf((index - 1) as f64 / 96.0) + 0.5).floor() as i32;
            let factor = if e >= 0 { format!("x{:.0}", scaled(1.0, e)) } else { format!("x{:.*}", (-e) as usize, scaled(1.0, e)) };
            println!("{}: EIA-96, {} is {} and {} is {}: {}", code, &code[..2], value, last, factor, show(scaled(value as f64, e)));
        } else {
            let mut n = 0;
            for &c in &chars[..len - 1] {
                n = n * 10 + c.to_digit(10).unwrap() as i32;
            }
            let e = last.to_digit(10).unwrap() as i32;
            let v = scaled(n as f64, e);
            if v == 0.0 {
                println!("{}: zero ohms, a jumper", code);
            } else {
                let words = if len == 3 { "three" } else { "four" };
                println!("{}: {} digits, {} then {} zeros: {}", code, words, n, e, show(v));
            }
        }
    }
}
