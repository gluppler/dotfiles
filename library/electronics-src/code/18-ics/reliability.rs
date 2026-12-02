// Turning a hot life test into a failure rate. Chemistry speeds up with temperature, and the Arrhenius
// model gives the acceleration from the use temperature to the test temperature (both in kelvin):
// AF = exp(Ea / k (1 / T_use - 1 / T_test)). A test of n parts for t hours with no failures sets an upper bound
// on the failure rate at a chosen confidence: FIT = chi^2 / (2 n t AF) x 10^9 failures per billion hours, where
// chi^2 for no failures is -2 ln(1 - confidence). MTTF = 10^9 / FIT hours.
fn main() {
    let (ea, kb): (f64, f64) = (0.7, 8.617333e-5);
    let (parts, hours, ttest): (f64, f64, f64) = (231.0, 1000.0, 125.0);
    println!("231 parts for 1000 h at a 125 C junction, no failures, activation energy 0.7 eV");
    println!("  use     AF     device hours      FIT 60 %   FIT 90 %   MTTF at 60 %, years");
    for tuse in [40.0f64, 55.0, 70.0, 85.0] {
        let af = (ea / kb * (1.0 / (tuse + 273.15) - 1.0 / (ttest + 273.15))).exp();
        let dh = parts * hours * af;
        let fit60 = -2.0 * (1.0f64 - 0.60).ln() / (2.0 * dh) * 1e9;
        let fit90 = -2.0 * (1.0f64 - 0.90).ln() / (2.0 * dh) * 1e9;
        println!("  {:.0} C {:7.1} {:15.0} {:11.1} {:10.1} {:12.0}", tuse, af, dh, fit60, fit90, 1e9 / fit60 / 8760.0);
    }
    let af10 = (ea / kb * (1.0 / (55.0 + 273.15) - 1.0 / (65.0 + 273.15))).exp();
    println!("10 C warmer, 55 to 65 C: {:.2} times the failure rate", af10);
    let fit: f64 = 20.0 * 51.0;
    println!("a board of 20 chips at 51 FIT each: {:.0} FIT, MTBF {:.0} h, {:.2} % chance of a failure in a year", fit, 1e9 / fit,
             (1.0 - (-fit * 8760.0 / 1e9).exp()) * 100.0);
}
