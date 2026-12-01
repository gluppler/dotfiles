// Capacitors across the mains. An X2 capacitor between line and neutral keeps its charge when the
// plug is pulled, so a bleeder resistor drains it: V(t) = V0 e^(-t / R C). The older rule of IEC
// 60950-1 was a time constant RC of at most 1 s. A Y2 capacitor from line to earth passes a leakage
// current I = 2 pi f C V into the earth wire, which safety standards cap.
use std::f64::consts::PI;

fn main() {
    let (vrms, f, c): (f64, f64, f64) = (230.0, 50.0, 470e-9);
    let peak = vrms * 2f64.sqrt();
    println!("230 V mains peaks at {:.1} V; 470 nF of X2 carries {:.2} mA while plugged in, and needs R <= {:.3} Mohm \
              for RC <= 1 s", peak, 2.0 * PI * f * c * vrms * 1e3, 1.0 / c / 1e6);
    for r in [1.0e6, 2.0e6, 3.3e6] {
        let tau = r * c;
        let verdict = if tau <= 1.0 { "meets" } else { "fails" };
        println!("  {:.1} Mohm: RC {:.3} s ({} the rule), under 60 V after {:.2} s, {:.2} mW wasted while plugged in",
                 r / 1e6, tau, verdict, tau * (peak / 60.0).ln(), vrms * vrms / r * 1e3);
    }
    println!("  2.0 Mohm as two 1.0 Mohm in series: {:.1} V peak across each", peak / 2.0);
    for cy in [1e-9, 2.2e-9, 4.7e-9] {
        println!("Y2 of {:.1} nF from line to earth: {:6.1} uA into the earth wire", cy * 1e9, 2.0 * PI * f * cy * vrms * 1e6);
    }
}
