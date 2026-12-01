// An NTC thermistor in a divider read by a 12-bit ADC, as in the figure: resistance, voltage and
// code at each temperature, the temperature read back through the beta equation, and the
// resolution near room temperature.

const R0: f64 = 10e3; // ohms at 25 C, on top of the divider; 10k below
const T0: f64 = 298.15;
const BETA: f64 = 3950.0;
const VREF: f64 = 3.3;

fn resistance(celsius: f64) -> f64 {
    R0 * (BETA * (1.0 / (celsius + 273.15) - 1.0 / T0)).exp()
}

/// 1/T = 1/T0 + ln(R/R0)/beta, from the middle of the ADC step.
fn temperature(code: i32) -> f64 {
    let v = (code as f64 + 0.5) * VREF / 4096.0;
    let r = R0 * (VREF - v) / v;
    1.0 / (1.0 / T0 + (r / R0).ln() / BETA) - 273.15
}

fn main() {
    println!("   C       R     V_out  code  read back");
    for celsius in [-20, 0, 25, 50, 75, 100] {
        let r = resistance(celsius as f64);
        let v = VREF * R0 / (R0 + r);
        let code = (v / VREF * 4096.0) as i32;
        println!("{:4} {:9.1}  {:.4}  {:4}  {:7.2}", celsius, r, v, code, temperature(code));
    }
    let code = (VREF * R0 / (R0 + resistance(25.0)) / VREF * 4096.0) as i32;
    println!("near 25 C one count is {:.4} degrees", temperature(code + 1) - temperature(code));
    let r = resistance(-20.0);
    println!("at -20 C the ADC sees {:.0} ohms of source: add the 100 nF capacitor", r * R0 / (r + R0));
}
