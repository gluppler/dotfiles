// Battery life with sleep: the average current for each fraction of time awake, the life of a
// CR2032 coin cell, and the point below which the sleep current decides everything.

fn main() {
    let (capacity, active, sleep): (f64, f64, f64) = (225.0, 20.0, 0.005); // mAh, and mA awake and asleep
    println!(" awake        average      life");
    for awake in [0.1, 0.01, 0.001, 0.0001, 0.0] {
        let average = awake * active + (1.0 - awake) * sleep;
        let hours = capacity / average;
        println!(
            "{:6.2}%  {:9.4} uA  {:7.0} h, {:6.0} days, {:5.1}% of it asleep",
            awake * 100.0,
            average * 1000.0,
            hours,
            hours / 24.0,
            (1.0 - awake) * sleep / average * 100.0
        );
    }
    println!(
        "asleep and awake draw the same charge at D = I_sleep / I_active = {:.3}%: below that, cut the sleep current",
        sleep / active * 100.0
    );
}
