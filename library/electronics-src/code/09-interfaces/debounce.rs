// Debouncing the button in the figure: the contact sampled every millisecond, and a new level
// accepted only after five equal readings in a row.

/// The contact in tenths of a millisecond: (when it changed, the new level). 1 is released.
const BOUNCE: [(i32, i32); 13] =
    [(0, 1), (50, 0), (54, 1), (59, 0), (61, 1), (68, 0), (70, 1), (73, 0), (250, 1), (253, 0), (258, 1), (260, 0), (264, 1)];

fn contact(ms: i32) -> i32 {
    let mut level = 1;
    for (when, value) in BOUNCE {
        if when <= ms * 10 {
            level = value;
        }
    }
    level
}

fn main() {
    let (mut state, mut count) = (1, 0);
    let (mut raw, mut clean, mut changes) = (String::new(), String::new(), Vec::new());
    for ms in 0..=40 {
        let sample = contact(ms);
        if sample == state {
            count = 0;
        } else {
            count += 1;
            if count >= 5 {
                // five readings in a row that differ from the output: accept the new level
                state = sample;
                count = 0;
                changes.push(ms);
            }
        }
        raw.push_str(&sample.to_string());
        clean.push_str(&state.to_string());
    }
    println!("ms         0         10        20        30        40");
    println!("raw        {}", raw);
    println!("debounced  {}", clean);
    println!("pressed: the output falls at {} ms, {} ms after the first bounce at 5 ms", changes[0], changes[0] - 5);
    println!("released: the output rises at {} ms, {} ms after the contact opens at 25 ms", changes[1], changes[1] - 25);
    let (r, c) = (raw.as_bytes(), clean.as_bytes());
    let (mut raw_changes, mut clean_changes) = (0, 0);
    for k in 1..=40 {
        if r[k] != r[k - 1] {
            raw_changes += 1;
        }
        if c[k] != c[k - 1] {
            clean_changes += 1;
        }
    }
    println!("level changes: {} in the raw samples, {} after debouncing", raw_changes, clean_changes);
}
