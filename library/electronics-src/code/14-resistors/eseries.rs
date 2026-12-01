// E-series values: n values per decade, each about 10^(1/n) times the last, rounded to two
// significant figures for E3 to E24 and three for E48 to E192. The rule against the old E24 list,
// whether a series with its tolerance covers every value, and the nearest values to some targets.

const E24: [i32; 24] = [10, 11, 12, 13, 15, 16, 18, 20, 22, 24, 27, 30, 33, 36, 39, 43, 47, 51, 56, 62, 68, 75, 82, 91];

// The k-th value of series En by the rule: 10..99 for n <= 24, 100..999 above.
fn rule(n: i32, k: i32) -> i32 {
    let scale: f64 = if n <= 24 { 10.0 } else { 100.0 };
    (scale * 10f64.powf(k as f64 / n as f64) + 0.5).floor() as i32
}

// Value k of En as used (E24 from its list); k = n is the first value of the next decade.
fn mantissa(n: i32, k: i32) -> i32 {
    if k == n {
        return if n <= 24 { 100 } else { 1000 };
    }
    if n == 24 { E24[k as usize] } else { rule(n, k) }
}

// 10 to the integer power e, as a double, by repeated multiplying.
fn power(e: i32) -> f64 {
    let mut p = 1.0;
    for _ in 0..e {
        p = p * 10.0;
    }
    p
}

fn main() {
    println!("E96 by the rule, 100 to 976:");
    for row in 0..8 {
        let line: Vec<String> = (0..12).map(|j| format!("{:4}", rule(96, 12 * row + j))).collect();
        println!("{}", line.join(" "));
    }
    println!("E24: the rule against the list in use:");
    for k in 0..24 {
        if rule(24, k) != E24[k as usize] {
            println!("  step {:2}: rule {}, in use {}", k, rule(24, k), E24[k as usize]);
        }
    }
    let pick = |every: usize| -> String { E24.iter().step_by(every).map(|v| v.to_string()).collect::<Vec<_>>().join(" ") };
    println!("E12 is every second E24 value: {}", pick(2));
    println!("E6 is every fourth: {} and E3 every eighth: {}", pick(4), pick(8));
    let series: [(i32, f64); 6] = [(6, 20.0), (12, 10.0), (24, 5.0), (48, 2.0), (96, 1.0), (192, 0.5)];
    for (n, tol) in series {
        let step = 10f64.powf(1.0 / n as f64);
        let span = (1.0 + tol / 100.0) / (1.0 - tol / 100.0);
        let verdict = if span >= step { "the tolerance bands overlap, every value is covered" } else { "gaps between the bands" };
        println!("E{:<3} at {:4.1}%: step x{:.4}, band spans x{:.4}: {}", n, tol, step, span, verdict);
    }
    let targets: [f64; 4] = [4900.0, 1234.0, 7000.0, 62.0];
    for target in targets {
        let d = target.log10().floor() as i32;
        for (n, digits) in [(24, 2), (96, 3)] {
            let (mut best, mut err) = (0.0, 1e9);
            for k in 0..=n {
                let e = d - (digits - 1);
                let value = if e >= 0 { mantissa(n, k) as f64 * power(e) } else { mantissa(n, k) as f64 / power(-e) };
                let gap = (target / value).ln().abs();
                if gap < err {
                    best = value;
                    err = gap;
                }
            }
            if n == 24 {
                print!("wanted {:.1} ohm: nearest E24 {:.1} ({:.2}%)", target, best, (best - target) / target * 100.0);
            } else {
                println!(", nearest E96 {:.1} ({:.2}%)", best, (best - target) / target * 100.0);
            }
        }
    }
}
