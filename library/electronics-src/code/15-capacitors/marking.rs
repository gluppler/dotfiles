// Reading a capacitor's markings. Three characters give the value in picofarads: two figures and a
// power of ten, so 104 is 10 x 10^4 pF, 100 nF, and 100 is only 10 pF; a 9 as the power means x 0.1,
// and R stands for the decimal point, as in 4R7. A letter after gives the tolerance, and a digit and a
// letter the rated voltage, as 1H for 50 V. Values are worked in tenths of a picofarad, as whole
// numbers, the way a decoder in hardware would hold them.

// The value in tenths of a picofarad, or -1 if the code makes no sense.
fn tenths(code: &str) -> i64 {
    let s = code.as_bytes();
    let (a, b, c) = (s[0] as i64 - 48, s[1] as i64 - 48, s[2] as i64 - 48);
    if s[1] == b'R' {
        return a * 10 + c;
    }
    if !(0..=9).contains(&a) || !(0..=9).contains(&b) || !(0..=9).contains(&c) || c == 8 {
        return -1;
    }
    if c == 9 {
        return a * 10 + b;
    }
    let mut value = (a * 10 + b) * 10;
    for _ in 0..c {
        value *= 10;
    }
    value
}

fn show(value: i64, unit: &str, scale: i64) -> String {
    let (whole, mut part, mut scale) = (value / scale, value % scale, scale);
    let mut text = whole.to_string();
    if part != 0 {
        text.push('.');
        while part != 0 {
            scale /= 10;
            text += &(part / scale).to_string();
            part %= scale;
        }
    }
    text + " " + unit
}

fn name(value: i64) -> String {
    if value < 10000 {
        show(value, "pF", 10)
    } else if value < 10000000 {
        show(value, "nF", 10000)
    } else {
        show(value, "uF", 10000000)
    }
}

const TOLERANCE: [(&str, &str); 9] = [("B", "+/-0.1 pF"), ("C", "+/-0.25 pF"), ("D", "+/-0.5 pF"), ("F", "+/-1%"),
    ("G", "+/-2%"), ("J", "+/-5%"), ("K", "+/-10%"), ("M", "+/-20%"), ("Z", "+80/-20%")];
const VOLTS: [(&str, &str); 11] = [("0G", "4"), ("0J", "6.3"), ("1A", "10"), ("1C", "16"), ("1E", "25"), ("1V", "35"),
    ("1H", "50"), ("2A", "100"), ("2E", "250"), ("2W", "450"), ("2J", "630")];

fn lookup(table: &[(&str, &'static str)], key: &str) -> &'static str {
    table.iter().find(|row| row.0 == key).map(|row| row.1).unwrap_or("?")
}

fn main() {
    for code in ["4R7", "109", "100", "101", "471", "222", "103", "473", "104", "224", "105", "226", "108"] {
        let value = tenths(code);
        if value >= 0 {
            println!("{}: {}", code, name(value));
        } else {
            println!("{}: not a value code", code);
        }
    }
    let parts: Vec<String> = TOLERANCE.iter().map(|(k, v)| format!("{} {}", k, v)).collect();
    println!("tolerance letters: {}", parts.join(", "));
    let parts: Vec<String> = VOLTS.iter().map(|(k, v)| format!("{} {} V", k, v)).collect();
    println!("voltage codes: {}", parts.join(", "));
    for mark in ["104K1H", "475M1A", "220J2A"] {
        println!("{}: {}, {}, {} V", mark, name(tenths(&mark[..3])), lookup(&TOLERANCE, &mark[3..4]), lookup(&VOLTS, &mark[4..]));
    }
}
