//! A quadrature decoder: the lookup table generated from the state sequence, a shaft turning
//! forwards then backwards with one missed edge, and speed from the count.
use std::f64::consts::PI;

/// A and B turning forwards: A leads B by a quarter cycle.
const SEQUENCE: [(usize, usize); 4] = [(0, 0), (1, 0), (1, 1), (0, 1)];

fn main() {
    // Previous AB in bits 3 and 2, new AB in bits 1 and 0: +1 forwards, -1 backwards, 0 otherwise.
    let mut step = [0i32; 16];
    for k in 0..4 {
        let (a, b) = SEQUENCE[k];
        let (na, nb) = SEQUENCE[(k + 1) % 4];
        step[a << 3 | b << 2 | na << 1 | nb] = 1;
        step[na << 3 | nb << 2 | a << 1 | b] = -1;
    }
    let listed: Vec<String> = step.iter().map(|v| v.to_string()).collect();
    println!("step[16] = {{{}}}", listed.join(", "));
    // Ten edges forwards, six back, a jump of two places (an edge missed), and two more forwards.
    let mut moves = vec![1i32; 10];
    moves.extend([-1; 6]);
    moves.push(2);
    moves.extend([1; 2]);
    let (mut place, mut count, mut errors, mut last) = (0i32, 0, 0, 0usize);
    for m in moves {
        place = (place + m).rem_euclid(4);
        let (a, b) = SEQUENCE[place as usize];
        let now = a << 1 | b;
        count += step[last << 2 | now];
        let missed = (last ^ now) == 3; // both lines changed at once: the table cannot say which way
        errors += missed as i32;
        println!(
            "{last:02b} -> {now:02b}: step {:2}, count {count:2}{}",
            step[last << 2 | now],
            if missed { ", an edge missed" } else { "" }
        );
        last = now;
    }
    println!("errors: {errors}");
    let (counts, dt) = (1440.0, 0.01); // counts a revolution (360 lines, four edges each), and the sampling period
    println!(
        "96 counts in 10 ms: omega = 2 pi dn / (N dt) = {:.3} rad/s, {:.0} rpm",
        2.0 * PI * 96.0 / (counts * dt),
        96.0 / (counts * dt) * 60.0
    );
    println!(
        "slowly, 3 counts in 10 ms reads {:.3} rad/s; timing 3.2 ms between edges reads {:.3} rad/s",
        2.0 * PI * 3.0 / (counts * dt),
        2.0 * PI / (counts * 0.0032)
    );
}
