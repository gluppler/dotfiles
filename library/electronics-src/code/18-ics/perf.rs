// How long a program takes: t = N CPI / f, the instruction count times the average clock cycles per
// instruction over the clock frequency. The average CPI is each class's CPI weighted by its share of the
// instructions. Amdahl's law: speeding up a fraction p of the work s times speeds up the whole only
// 1 / ((1 - p) + p / s), never more than 1 / (1 - p) however many cores share the work.
fn main() {
    let mix: [(&str, f64, f64); 4] = [("ALU", 0.50, 1.0), ("load and store", 0.30, 1.5), ("branch", 0.15, 2.0),
                                      ("multiply and divide", 0.05, 4.0)];
    let mut cpi = 0.0;
    for &(_, share, c) in mix.iter() {
        cpi += share * c;
    }
    println!("average CPI of the mix: {:.2}", cpi);
    for &(name, share, c) in mix.iter() {
        println!("  {}: {:.0} % of instructions, {:.1} % of the cycles", name, share * 100.0, share * c / cpi * 100.0);
    }
    let n: f64 = 2.0e9;
    let cores: [(&str, f64, f64); 3] = [("core A at 1.5 GHz", 1.5e9, cpi), ("core B at 2.0 GHz, CPI 1.9", 2.0e9, 1.9),
                                        ("core C at 1.2 GHz, CPI 1.1", 1.2e9, 1.1)];
    for &(name, f, c) in cores.iter() {
        println!("2 billion instructions on {}: {:.3} s", name, n * c / f);
    }
    println!("Amdahl's law, speed-up on n cores when a fraction p runs in parallel:");
    println!("     p       2       4       8      16      64    1024   limit");
    for p in [0.50f64, 0.90, 0.95, 0.99] {
        let mut row = format!("  {:.2}", p);
        for count in [2, 4, 8, 16, 64, 1024] {
            row += &format!(" {:7.2}", 1.0 / ((1.0 - p) + p / count as f64));
        }
        println!("{} {:7.1}", row, 1.0 / (1.0 - p));
    }
    println!("a loop taking 60 % of the time made 10 times faster: {:.2} times faster overall", 1.0 / (0.4 + 0.6 / 10.0));
}
