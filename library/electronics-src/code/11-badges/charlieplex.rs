// Charlieplexing: n pins drive n (n - 1) LEDs, one between every ordered pair of pins. Each
// step drives one pin high and one low and leaves the rest floating; the scan lights each LED
// for 1/N of the time, so it needs N times the current to look as bright.

fn main() {
    let n = 3;
    let names = ['A', 'B', 'C'];
    let mut step = 0;
    for high in 0..n {
        for low in 0..n {
            if high != low {
                let pins: Vec<char> = (0..n).map(|pin| if pin == high { '1' } else if pin == low { '0' } else { 'z' }).collect();
                println!(
                    "step {}: A B C = {} {} {}, lighting the LED from {} to {}",
                    step, pins[0], pins[1], pins[2], names[high], names[low]
                );
                step += 1;
            }
        }
    }
    println!("pins  LEDs   each lit  peak current for 1 mA average");
    for n in [2, 3, 4, 5, 6, 8, 10] {
        let leds = n * (n - 1);
        println!(
            "{:4}  {:4}  {:7.2}%  {:3} mA{}",
            n,
            leds,
            100.0 / leds as f64,
            leds,
            if leds > 20 { ", more than a pin can give" } else { "" }
        );
    }
    let cases: [(f64, f64, &str); 3] = [(3.3, 1.8, "red"), (5.0, 1.8, "red"), (5.0, 3.0, "blue")];
    for (supply, vf, colour) in cases {
        let words = if supply < 2.0 * vf { "the floating pins' paths stay dark" } else { "two LEDs in series glow faintly" };
        println!("{:.1} V with {:4} LEDs at {:.1} V: two in series need {:.1} V, so {}", supply, colour, vf, 2.0 * vf, words);
    }
}
