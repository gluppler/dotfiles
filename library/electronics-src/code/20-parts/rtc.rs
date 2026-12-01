// Clock error. A clock whose crystal is off by e parts per million gains or loses e microseconds every second:
// 20 ppm is 1.7 seconds a day and ten minutes a year. A 32.768 kHz tuning-fork crystal runs fastest at its
// turnover temperature, about 25 C, and slower on either side along a parabola, 0.034 ppm per degree squared. A
// real-time clock can be trimmed digitally: in a window of 64 seconds, 2^21 cycles, a calibration value n makes
// n of the seconds one cycle shorter, speeding the clock by n / 2^21, about 0.477 ppm a step. The Verilog module
// is that divider; its testbench runs a copy scaled down to 16 cycles a second and 8-second windows.
fn main() {
    println!("  error ppm   s per day   s per 30 days   min per year");
    for ppm in [1, 5, 10, 20, 50, 100] {
        let day = ppm as f64 * 0.0864;
        println!("{:11}{:12.3}{:16.2}{:15.2}", ppm, day, day * 30.0, day * 365.0 / 60.0);
    }
    println!("a 32.768 kHz tuning fork, turnover 25 C, 0.034 ppm per C squared");
    println!("  temperature C   slow by ppm   s per day");
    for t in [-20, -10, 0, 10, 25, 40, 60, 85] {
        let slow = 0.034 * (t - 25) as f64 * (t - 25) as f64;
        println!("{:15}{:14.2}{:12.2}", t, slow, slow * 0.0864);
    }
    let step = 1e6 / 2097152.0;
    println!("digital trim, n of every 64 seconds one cycle short: {:.4} ppm a step", step);
    println!("  slow by ppm    n   left ppm");
    for slow in [3.0, 8.3, 21.25, 29.0] {
        let n = (slow / step + 0.5) as i32;
        println!("{:13.2}{:5}{:11.3}", slow, n, slow - n as f64 * step);
    }
    let (div, win, trim) = (16, 8, 3);
    let (mut count, mut sec, mut cycles) = (0, 0, 0);
    let mut lengths: Vec<i32> = Vec::new();
    for _ in 0..2 * div * win {
        cycles += 1;
        let last = if sec < trim { div - 2 } else { div - 1 };
        if count == last {
            count = 0;
            sec = if sec == win - 1 { 0 } else { sec + 1 };
            lengths.push(cycles);
            cycles = 0;
        } else {
            count += 1;
        }
    }
    println!("scaled down: {} cycles a second, {}-second windows, trim {}", div, win, trim);
    let words: Vec<String> = lengths.iter().map(|n| n.to_string()).collect();
    println!("  second lengths: {}", words.join(" "));
    let total: i32 = lengths[..win as usize].iter().sum();
    println!("  cycles per window: {} instead of {}", total, div * win);
}
