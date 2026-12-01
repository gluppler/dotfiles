// A relay coil is an inductance L in series with a resistance R. At its rated voltage it draws V / R; once the
// armature has pulled in it holds at well under that, and since a coil's power goes as the square of its voltage,
// driving it with PWM after pull-in saves most of the power. When the driver turns off, the coil's current must
// keep flowing somewhere. Through a plain diode it decays slowly, with time constant L / R, so the contacts open
// late and slowly; a Zener in series with the diode lets the switch's voltage rise to V + Vz + Vd and stops the
// current in t = (L / R) ln(1 + I R / (Vz + Vd)). The Verilog module is the driver: full on for the pull-in time,
// then PWM; its testbench counts in clocks rather than milliseconds.
fn main() {
    println!("  coil      ohm     mA    mW   held by PWM at 40 %, mW");
    let coils: [(f64, f64); 3] = [(5.0, 70.0), (12.0, 400.0), (24.0, 1600.0)];
    for (v, r) in coils {
        println!("  {:4.0} V{:8.0}{:7.1}{:6.0}{:12.1}", v, r, v / r * 1000.0, v * v / r * 1000.0,
                 0.16 * v * v / r * 1000.0);
    }
    let (inductance, r, v): (f64, f64, f64) = (0.5, 400.0, 12.0);
    let i = v / r;
    let tau = inductance / r;
    println!("the 12 V coil, {:.1} H: {:.0} mA, L / R = {:.3} ms", inductance, i * 1000.0, tau * 1000.0);
    println!("  clamp                 switch sees V   current gone after ms");
    let clamps: [(&str, f64); 4] = [("diode", 0.7), ("diode and 12 V Zener", 12.7), ("diode and 24 V Zener", 24.7),
                                    ("diode and 33 V Zener", 33.7)];
    for (name, clamp) in clamps {
        println!("  {:<22}{:13.1}{:24.3}", name, v + clamp, tau * (1.0 + i * r / clamp).ln() * 1000.0);
    }
    println!("with no clamp, stopping {:.0} mA in 100 ns would take L dI/dt = {:.0} V; something breaks down first",
             i * 1000.0, inductance * i / 100e-9);
    let (pull, period, high) = (6, 5, 2);
    let (mut t, mut phase) = (0, 0);
    let (mut ons, mut drives) = (String::new(), String::new());
    for cycle in 0..26 {
        let on = (2..22).contains(&cycle);
        let drive;
        if !on {
            t = 0;
            phase = 0;
            drive = 0;
        } else if t < pull {
            t += 1;
            drive = 1;
        } else {
            drive = if phase < high { 1 } else { 0 };
            phase = if phase == period - 1 { 0 } else { phase + 1 };
        }
        ons.push(if on { '1' } else { '0' });
        drives += &drive.to_string();
    }
    println!("driver: pull-in for {} clocks, then {} of every {}", pull, high, period);
    println!("  on     {}", ons);
    println!("  drive  {}", drives);
}
