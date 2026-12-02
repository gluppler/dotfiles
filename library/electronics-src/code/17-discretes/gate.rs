// Driving a MOSFET's gate. Switching means delivering the gate charge Qg; the drain voltage swings while
// the gate waits on its Miller plateau, for about Qgd / IG, and the driver spends Qg VDRV a cycle, so it
// draws Qg VDRV f. In a half bridge one switch must be fully off before the other turns on: the dead time
// must exceed the slowest turn-off, delay plus fall, less the quickest turn-on delay. The hardware makes
// two gate signals from one PWM signal, turning each on only once the PWM has held its new level for DEAD
// clocks, so the two are never on together.

fn main() {
    let (qg, qgd, vdrv, vplat, rg, f): (f64, f64, f64, f64, f64, f64) = (40e-9, 12e-9, 10.0, 4.5, 5.0, 200e3);
    let ig = (vdrv - vplat) / rg;
    let t = qgd / ig;
    println!("Qg {:.0} nC, Qgd {:.0} nC, 10 V through 5 ohm: {:.2} A on the plateau, the drain swings in about {:.1} ns",
             qg * 1e9, qgd * 1e9, ig, t * 1e9);
    println!("the driver draws {:.0} mW at 200 kHz", qg * vdrv * f * 1000.0);
    for v in [24.0f64, 48.0] {
        println!("  switching {:.0} V at 10 A: about {:.2} W in the transitions, on and off", v, v * 10.0 * t * f);
    }
    let (doff, tf, don): (f64, f64, f64) = (40e-9, 20e-9, 10e-9);
    let need = (doff + tf - don) * 1.3;
    println!("turn-off delay 40 ns, fall 20 ns, turn-on delay 10 ns, 30 % margin: dead time {:.0} ns, {} clocks of 10 ns",
             need * 1e9, (need / 10e-9).ceil() as i32);
    const PERIOD: i32 = 24;
    const DUTY: i32 = 10;
    const DEAD: usize = 3;
    let mut history = [0i32; DEAD];
    let (mut count, mut both, mut gaps) = (0i32, 0i32, 0i32);
    let (mut hi_line, mut lo_line) = (String::new(), String::new());
    for _ in 0..48 {
        let pwm = if count < DUTY { 1 } else { 0 };
        let hi = if pwm == 1 && history.iter().all(|&h| h == 1) { 1 } else { 0 };
        let lo = if pwm == 0 && history.iter().all(|&h| h == 0) { 1 } else { 0 };
        for k in (1..DEAD).rev() {
            history[k] = history[k - 1];
        }
        history[0] = pwm;
        count = if count == PERIOD - 1 { 0 } else { count + 1 };
        hi_line.push(if hi == 1 { '#' } else { '.' });
        lo_line.push(if lo == 1 { '#' } else { '.' });
        both += hi * lo;
        gaps += (1 - hi) * (1 - lo);
    }
    println!("two periods of 24 clocks, PWM high for 10, dead time {} clocks:", DEAD);
    println!("  high side {}", hi_line);
    println!("  low side  {}", lo_line);
    println!("  clocks with both on: {}; with both off: {}", both, gaps);
}
