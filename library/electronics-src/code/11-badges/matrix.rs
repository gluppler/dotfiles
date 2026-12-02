// A key matrix: keys and pins for each shape, the fewest pins for a number of keys, and the
// scan of the figure's matrix with keys 0,0, 0,1 and 1,0 pressed, with a diode at each key and
// without. A low level spreads from the driven row through pressed keys; without diodes it can
// also spread back out of a row, and a key that is not pressed reads as pressed.

const PRESSED: [(u32, u32); 3] = [(0, 0), (0, 1), (1, 0)];

/// Bit c set if column c reads low while `row` is driven low.
fn columns_low(row: u32, diodes: bool) -> u32 {
    let (mut rows, mut cols, mut changed) = (1 << row, 0u32, true); // the nets pulled low
    while changed {
        changed = false;
        for (r, c) in PRESSED {
            if rows >> r & 1 == 1 && cols >> c & 1 == 0 {
                // from the column through the key into the row
                cols |= 1 << c;
                changed = true;
            }
            if !diodes && cols >> c & 1 == 1 && rows >> r & 1 == 0 {
                // back out into another row
                rows |= 1 << r;
                changed = true;
            }
        }
    }
    cols
}

fn main() {
    for (rows, columns) in [(3, 3), (4, 4), (5, 12), (8, 8)] {
        println!("{} x {:2}: {:3} keys on {:2} pins", rows, columns, rows * columns, rows + columns);
    }
    for keys in [16, 60, 104] {
        let (mut best, mut shape) = (0, (0, 0));
        for r in 1..=keys {
            let c = (keys + r - 1) / r;
            if best == 0 || r + c < best {
                best = r + c;
                shape = (r, c);
            }
        }
        println!("{:3} keys need at least {} pins, as {} rows of {}", keys, best, shape.0, shape.1);
    }
    for diodes in [true, false] {
        println!("{}", if diodes { "with a diode at each key:" } else { "without diodes:" });
        for row in 0..3 {
            let cols = columns_low(row, diodes);
            let mut reads = String::new();
            let mut keys = String::new();
            for c in 0..3 {
                reads.push(if cols >> c & 1 == 1 { '0' } else { '1' });
                if cols >> c & 1 == 1 {
                    let ghost = if PRESSED.contains(&(row, c)) { "" } else { " (a ghost)" };
                    keys += &format!(" {},{}{}", row, c, ghost);
                }
            }
            println!("  row {} low: columns read {}, keys{}", row, reads, if keys.is_empty() { " none" } else { &keys });
        }
    }
}
