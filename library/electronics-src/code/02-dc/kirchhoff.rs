//! Kirchhoff's laws checked: the currents at a node, and the voltages round a loop.

/// Rounding can leave a remainder such as -4e-16 where the answer is zero; show it as zero.
fn tidy(x: f64) -> f64 {
    if x.abs() < 1e-9 {
        0.0
    } else {
        x
    }
}

fn main() {
    // Currents into one node, in milliamperes: positive flows in, negative flows out.
    let node = [3.0_f64, -1.0, -2.0];
    let mut total = 0.0;
    for i in node {
        total += i;
    }
    println!(
        "node: {:.1} mA in, {:.1} mA and {:.1} mA out, signed sum {:.3} mA",
        node[0],
        -node[1],
        -node[2],
        tidy(total)
    );

    // A 9 V battery driving 1k, 2k and 3k in series: one loop, one current.
    let (battery, resistors) = (9.0_f64, [1000.0_f64, 2000.0, 3000.0]);
    let mut total_r = 0.0;
    for r in resistors {
        total_r += r;
    }
    let current = battery / total_r;
    println!("loop: {:.3} mA through {:.0}k", current * 1e3, total_r / 1000.0);
    let mut potential = battery;
    println!("  the battery lifts the walk to {potential:.3} V");
    for (k, r) in resistors.iter().enumerate() {
        let drop = current * r;
        potential -= drop;
        println!("  R{}, {:.0}k, drops {drop:.3} V, leaving {:.3} V", k + 1, r / 1000.0, tidy(potential));
    }
    println!("  back at the start at {:.3} V: the rises and drops sum to zero", tidy(potential));
}
