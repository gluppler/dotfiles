// Four caches of 1 KiB with 16-byte lines and least-recently-used replacement, against four ways of walking
// memory. A line's address splits into a tag, a set index and an offset; with W ways a cache has 64 / W sets, and
// a line may sit in any way of its own set. Arrays exactly 1 KiB apart land in the same sets: a direct-mapped
// cache throws each line out to load the other array's, and three arrays defeat two ways. Walking a 32 x 32
// matrix of 4-byte numbers down its columns strides 128 bytes, which crowds a few sets; only full associativity
// keeps the lines long enough to reuse. Average access time = hit time + miss rate x miss penalty, level by level.
fn run(ways: usize, trace: &[usize]) -> usize {
    let sets = 64 / ways;
    let mut tags = [usize::MAX; 64];
    let mut used = [0usize; 64];
    let mut hits = 0;
    for (t, addr) in trace.iter().enumerate() {
        let line = addr / 16;
        let (s, tag) = (line % sets, line / sets);
        let base = s * ways;
        let mut way = None;
        for w in base..base + ways {
            if tags[w] == tag {
                way = Some(w);
            }
        }
        let way = match way {
            Some(w) => {
                hits += 1;
                w
            }
            None => {
                let mut way = base;
                for w in base..base + ways {
                    if used[w] < used[way] {
                        way = w;
                    }
                }
                tags[way] = tag;
                way
            }
        };
        used[way] = t + 1;
    }
    hits
}

fn main() {
    let (mut two, mut three, mut rows, mut cols) = (vec![], vec![], vec![], vec![]);
    for i in 0..256 {
        two.extend([4 * i, 1024 + 4 * i]);
        three.extend([4 * i, 1024 + 4 * i, 2048 + 4 * i]);
    }
    for r in 0..32 {
        for c in 0..32 {
            rows.push(4 * (32 * r + c));
            cols.push(4 * (32 * c + r));
        }
    }
    let names = ["a[i] + b[i], arrays 1 KiB apart", "a[i] + b[i] + c[i], 1 KiB apart",
                 "32 x 32 matrix, along its rows", "32 x 32 matrix, down its columns"];
    println!("hit rate, %                        direct  2-way  4-way  fully");
    for (n, trace) in [two, three, rows, cols].iter().enumerate() {
        print!("{:<34}", names[n]);
        for ways in [1, 2, 4, 64] {
            print!("{:7.1}", 100.0 * run(ways, trace) as f64 / trace.len() as f64);
        }
        println!();
    }
    let (l1, m1, l2, m2, dram): (f64, f64, f64, f64, f64) = (1.0, 0.05, 4.0, 0.20, 80.0);
    println!("L1 {:.0} ns, {:.0} % misses; L2 {:.0} ns, {:.0} % of those miss; DRAM {:.0} ns", l1, m1 * 100.0, l2,
             m2 * 100.0, dram);
    println!("  average access, L1 and DRAM:        {:.2} ns", l1 + m1 * dram);
    println!("  average access, L1, L2 and DRAM:    {:.2} ns", l1 + m1 * (l2 + m2 * dram));
}
