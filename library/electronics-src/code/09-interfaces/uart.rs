// UART timing: bit time and throughput, the baud-rate divisor from a 16 MHz clock and the
// error it leaves, how far a receiver drifts by the stop bit, and the frame for the letter A.

fn main() {
    let f_clk = 16e6;
    println!("   baud   bit time  bytes/s  divisor  actual baud   error");
    for baud in [9600, 19200, 57600, 115200, 1000000] {
        let divisor = (f_clk / (16 * baud) as f64 + 0.5) as i32; // the nearest whole divisor, with 16 samples a bit
        let actual = f_clk / (16 * divisor) as f64;
        let error = (actual - baud as f64) / baud as f64 * 100.0;
        println!(
            "{:7} {:7.2} us  {:7.0}  {:7}  {:11.1}  {:5.2}%",
            baud,
            1e6 / baud as f64,
            baud as f64 / 10.0,
            divisor,
            actual,
            error
        );
    }
    for error in [0.16, 2.0, 3.55] {
        println!(
            "{:.2}% off: by the middle of the stop bit the receiver samples {:.3} bits from where it should",
            error,
            9.5 * error / 100.0
        );
    }
    println!(
        "at {:.2}% the sample leaves the stop bit altogether; edge detection and noise use up much of that",
        0.5 / 9.5 * 100.0
    );
    let mut bits = vec![0]; // start, D0 to D7, stop
    for k in 0..8 {
        bits.push((0x41 >> k) & 1);
    }
    bits.push(1);
    let data: String = bits[1..9].iter().map(|b| b.to_string()).collect();
    println!(
        "0x41, the letter A, in 8N1 as sent: {} {} {}, {:.1} us at 115200 baud",
        bits[0],
        data,
        bits[9],
        10.0 / 115200.0 * 1e6
    );
}
