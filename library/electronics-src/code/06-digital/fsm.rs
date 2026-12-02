//! A traffic light as a state machine, run from a 32-bit millisecond clock that wraps round.

#[derive(Clone, Copy)]
enum State {
    Green,
    Yellow,
    Red,
}

impl State {
    /// The next state, and how long to stay in this one, in milliseconds.
    fn step(self) -> (State, u32, &'static str) {
        match self {
            State::Green => (State::Yellow, 30000, "GREEN"),
            State::Yellow => (State::Red, 4000, "YELLOW"),
            State::Red => (State::Green, 30000, "RED"),
        }
    }
}

fn main() {
    let start = u32::MAX - 9999; // the clock wraps to 0 ten seconds in
    let (mut now, mut since) = (State::Green, start);
    println!("clock starts at {start}, ten seconds before it wraps");
    for t in 1..=140000u32 {
        let ms = start.wrapping_add(t); // wraps, as a hardware counter does
        let (next, hold, _) = now.step();
        // Unsigned subtraction: the elapsed time stays right across the wrap.
        if ms.wrapping_sub(since) >= hold {
            now = next;
            since = ms;
            println!("after {t:6} ms (clock {ms:10}): {}", now.step().2);
        }
    }
}
