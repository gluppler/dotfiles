//! Choosing termination resistors, and what each one costs in current and power.

/// Pull-up and pull-down whose parallel value is z0 and whose open voltage is vtt.
fn thevenin(vcc: f64, vtt: f64, z0: f64) -> (f64, f64) {
    (z0 * vcc / vtt, z0 * vcc / (vcc - vtt))
}

fn main() {
    let (vcc, z0, r_out, delay, clock): (f64, f64, f64, f64, f64) = (3.3, 50.0, 15.0, 2e-9, 10e-9);
    println!(
        "{vcc:.1} V driver with {r_out:.0} ohm output resistance, {z0:.0} ohm line, {:.0} ns long:",
        delay * 1e9
    );
    println!("  series: {:.0} ohm at the driver; no current once the line settles", z0 - r_out);
    println!("  end, to ground: {:.1} mA and {:.1} mW while high", vcc / z0 * 1e3, vcc * vcc / z0 * 1e3);
    let (up, down) = thevenin(vcc, vcc / 2.0, z0);
    println!(
        "  Thevenin to {:.2} V: {up:.0} ohm up, {down:.0} ohm down; {:.1} mW while driven, {:.1} mA either way",
        vcc / 2.0,
        vcc * vcc / down * 1e3,
        vcc / 2.0 / z0 * 1e3
    );
    println!(
        "  RC, DC-balanced data: {z0:.0} ohm, {:.1} mW; C at least {:.1} nF (RC ten clock periods of {:.0} ns)",
        vcc * vcc / (4.0 * z0) * 1e3,
        10.0 * clock / z0 * 1e9,
        clock * 1e9
    );
    println!(
        "  round trip {:.0} ns: ringing is likely without termination once that exceeds the rise time",
        2.0 * delay * 1e9
    );
}
