//! The fastest clock between two flip-flops, and the hold-time check.

fn main() {
    let (t_cq, t_su) = (5.0, 2.0); // ns: clock to output, and setup time
    for t_pd in [3.0, 8.0, 20.0, 43.0_f64] {
        let period = t_cq + t_pd + t_su;
        println!("logic delay {t_pd:4.1} ns: period at least {period:4.1} ns, f_max {:6.1} MHz", 1e3 / period);
    }
    for (name, cq, pd_min, hold) in [
        ("slow flip-flops", 5.0, 0.0, 1.0_f64),
        ("fast flip-flops, a wire between", 0.3, 0.0, 0.5),
        ("the same with a buffer added", 0.3, 0.4, 0.5),
    ] {
        let verdict = if cq + pd_min >= hold { "met" } else { "violated" };
        println!("{name}: t_cq + t_pd,min = {:.1} ns against t_h {hold:.1} ns, hold {verdict}", cq + pd_min);
    }
}
