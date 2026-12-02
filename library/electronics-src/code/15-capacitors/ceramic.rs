// Class 2 ceramic capacitors. The EIA code gives the temperature range and how far the value may
// move across it: X7R is -55 to 125 C within 15 %. They also age, losing a fixed share per decade of
// hours since they were last heated past their Curie point, C(t) = C(1 h) (1 - k log10 t); and they
// lose value under DC bias, read here from a curve like the ones datasheets print.

const CURVE: [(f64, f64); 7] = [(0.0, 100.0), (1.0, 92.0), (2.0, 78.0), (3.0, 62.0), (4.0, 49.0), (5.0, 39.0), (6.3, 30.0)];

// Percent of the 0 V value left at v volts, between the points of the curve.
fn bias(v: f64) -> f64 {
    for i in 0..CURVE.len() - 1 {
        let ((v1, c1), (v2, c2)) = (CURVE[i], CURVE[i + 1]);
        if v <= v2 {
            return c1 + (c2 - c1) * (v - v1) / (v2 - v1);
        }
    }
    CURVE[CURVE.len() - 1].1
}

fn main() {
    for code in ["X7R", "X5R", "X6S", "X8R", "Y5V", "Z5U"] {
        let c: Vec<char> = code.chars().collect();
        let low = match c[0] { 'X' => -55, 'Y' => -30, _ => 10 };
        let high = [65, 85, 105, 125, 150, 200][(c[1] as u8 - b'4') as usize];
        let change = match c[2] {
            'P' => "+/-10%",
            'R' => "+/-15%",
            'S' => "+/-22%",
            'T' => "+22/-33%",
            'U' => "+22/-56%",
            _ => "+22/-82%",
        };
        println!("{}: {} C to {} C, the value within {} of its 25 C value", code, low, high, change);
    }
    for (code, k) in [("X7R", 1.5), ("X5R", 2.5), ("Y5V", 6.0)] {
        println!("{} ageing {:.1}% a decade: 1000 h {:.1}%, 10 years {:.1}%", code, k, -k * 1000f64.log10(),
                 -k * 87660f64.log10());
    }
    println!("a 10 uF 6.3 V X5R 0603 under DC bias:");
    for volts in [1.8, 3.3, 5.0] {
        println!("  at {:.1} V: {:.1}% left, {:.2} uF", volts, bias(volts), 10.0 * bias(volts) / 100.0);
    }
    let worst = 10.0 * 0.9 * bias(3.3) / 100.0 * (1.0 - 2.5 * 3.0 / 100.0) * 0.85;
    println!("at 3.3 V after 1000 h, at 85 C, and 10% low from the factory: {:.2} uF of the 10 marked", worst);
}
