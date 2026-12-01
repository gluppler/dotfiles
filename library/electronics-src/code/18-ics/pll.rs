// Setting a PLL. The reference is divided by M, the VCO runs at N times that, and the output is the VCO
// divided by P: f_out = f_in N / (M P). The comparison frequency f_in / M and the VCO each have a working
// range, so the search tries every M, N and P that keeps both in range and keeps the closest output. Ties go
// to the smallest M: the highest comparison frequency gives the least jitter. All in whole kilohertz.
fn main() {
    let fin: i64 = 25000;
    println!("25 MHz crystal; f_in / M from 1 to 2 MHz, VCO from 100 to 432 MHz, P = 2, 4, 6 or 8");
    for target in [168000i64, 180000, 100000, 72000, 133000, 147456] {
        let (mut berr, mut bm, mut bn, mut bp): (i64, i64, i64, i64) = (0, 0, 0, 0);
        let mut found = false;
        for m in 2..64i64 {
            if fin < 1000 * m || fin > 2000 * m {
                continue;
            }
            for n in 50..433i64 {
                if fin * n < 100000 * m || fin * n > 432000 * m {
                    continue;
                }
                for p in [2i64, 4, 6, 8] {
                    let err = (fin * n - target * m * p).abs();
                    if !found || err * bm * bp < berr * m * p {
                        found = true;
                        berr = err;
                        bm = m;
                        bn = n;
                        bp = p;
                    }
                }
            }
        }
        let out = fin as f64 * 1000.0 * bn as f64 / (bm * bp) as f64;
        let ppm = (out - target as f64 * 1000.0) / (target as f64 * 1000.0) * 1e6;
        println!("  {:8.3} MHz: M {:2}, N {:3}, P {}: VCO {:8.3} MHz, out {:10.6} MHz, {:8.1} ppm", target as f64 / 1000.0,
                 bm, bn, bp, fin as f64 / 1000.0 * bn as f64 / bm as f64, out / 1e6, ppm);
    }
}
