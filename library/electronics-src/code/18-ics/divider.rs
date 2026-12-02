// Dividing a clock by N with a 50 % duty cycle. A counter runs 0 to N - 1 on rising edges, and a flip-flop a
// is high while the counter is below (N + 1) / 2. For even N that is half the cycles and a is the output. For
// odd N, a is high half a clock too long, so a second flip-flop b copies a on falling edges and the output is
// a AND b, which trims the extra half clock. The model steps through rising and falling edges in turn, as the
// Verilog module oddiv does in hardware.
const STEPS: usize = 30;

fn run(divide: usize) -> (Vec<usize>, Vec<usize>) {
    let (mut count, mut a, mut b): (usize, usize, usize) = (0, 1, 0);
    let (mut clk, mut out) = (Vec::new(), Vec::new());
    for h in 0..STEPS {
        if h % 2 == 0 {
            count = if count == divide - 1 { 0 } else { count + 1 };
            a = if count < (divide + 1) / 2 { 1 } else { 0 };
        } else {
            b = a;
        }
        clk.push(1 - h % 2);
        out.push(if divide % 2 == 1 { a & b } else { a });
    }
    (clk, out)
}

fn show(bits: &[usize]) -> String {
    bits.iter().map(|&v| if v == 1 { '#' } else { '.' }).collect()
}

fn main() {
    let (clk, _) = run(2);
    println!("clock      {}", show(&clk));
    for divide in [2usize, 3, 5] {
        let (_, out) = run(divide);
        let high: usize = out[STEPS - 2 * divide..].iter().sum();
        println!("divide {}   {}  high {} of {} half clocks, the last period", divide, show(&out), high, 2 * divide);
    }
}
