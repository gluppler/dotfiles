// Charging a small LiPo cell through an MCP73831, whose PROG resistor sets the current,
// I = 1000 V / R_PROG. Then a simple cell, a voltage rising in a straight line from 3.0 V empty
// to 4.2 V full behind 1 ohm of resistance, charged a second at a time: constant current until
// the charger's 4.2 V limit, then constant voltage until the current falls to a tenth.

fn main() {
    for r_prog in [2000, 4700, 6800, 10000, 20000] {
        println!("R_PROG {:4.1} k: {:5.1} mA", r_prog as f64 / 1000.0, 1000.0 / r_prog as f64 * 1000.0);
    }
    let capacity: f64 = 0.150; // Ah: a 150 mAh cell
    let target = capacity * 1.0; // 1C
    println!(
        "for 1C on a {:.0} mAh cell: R_PROG = {:.0} ohms; fit 6.8k, {:.1} mA",
        capacity * 1000.0,
        1000.0 / target,
        1000.0 / 6800.0 * 1000.0
    );
    let setting = 1000.0 / 6800.0;
    let resistance = 1.0;
    let mut soc: f64 = 0.1;
    let (mut t, mut switched) = (0, 0);
    loop {
        let ocv = 3.0 + 1.2 * soc; // the cell's own voltage
        let mut current = setting;
        if ocv + current * resistance > 4.2 {
            // the charger holds 4.2 V at the cell
            current = (4.2 - ocv) / resistance;
            if switched == 0 {
                switched = t;
            }
        }
        if current < setting / 10.0 {
            break;
        }
        if t % 600 == 0 {
            println!(
                "{:3} min: cell {:.3} V, {:5.1} mA, {:4.1}% charged, {}",
                t / 60,
                ocv + current * resistance,
                current * 1000.0,
                soc * 100.0,
                if switched == 0 { "constant current" } else { "constant voltage" }
            );
        }
        soc += current / (capacity * 3600.0); // one second's charge
        t += 1;
    }
    println!(
        "constant voltage from {:.1} min; the current fell to a tenth at {:.1} min, {:.1}% charged",
        switched as f64 / 60.0,
        t as f64 / 60.0,
        soc * 100.0
    );
}
