// DRAM speeds in cycles and in time. A DDR bus moves two transfers per clock, so the clock is half the transfer
// rate and CAS latency CL cycles take CL x 2000 / rate nanoseconds; peak bandwidth is rate x bus width / 8.
// Each generation doubled the rate while the latency in nanoseconds stayed near 14 ns. A read finds its row
// already open (a hit: CL plus the burst), the bank idle (tRCD + CL + burst) or another row open (tRP + tRCD +
// CL + burst). Random lines from one bank come no faster than one per row cycle, tRC.
fn main() {
    let ddr = ["DDR-400", "DDR2-800", "DDR3-1600", "DDR4-2400", "DDR4-3200", "DDR5-4800", "DDR5-6400"];
    let rates = [400, 800, 1600, 2400, 3200, 4800, 6400];
    let cls = [3, 5, 11, 17, 22, 40, 52];
    println!("part          clock MHz  CL  latency ns  bus bits  peak GB/s");
    for i in 0..7 {
        println!("{:<12}{:10}{:5}{:11.2}{:10}{:11.1}", ddr[i], rates[i] / 2, cls[i],
                 cls[i] as f64 * 2000.0 / rates[i] as f64, 64, rates[i] as f64 * 64.0 / 8000.0);
    }
    let other = ["LPDDR4X", "LPDDR5", "GDDR6", "HBM2E", "HBM3"];
    let what = ["phone, 4 channels", "phone, 4 channels", "graphics card, 8 chips", "accelerator, 4 stacks",
                "accelerator, 5 stacks"];
    let gbps: [f64; 5] = [4.266, 6.4, 16.0, 3.2, 6.4];
    let pins = [16, 16, 32, 1024, 1024];
    let count = [4.0, 4.0, 8.0, 4.0, 5.0];
    println!("other DRAMs   Gb/s per pin  pins  GB/s per device  in a system");
    for i in 0..5 {
        let each = gbps[i] * pins[i] as f64 / 8.0;
        println!("{:<14}{:12.3}{:6}{:17.1}  {:.1} GB/s, {}", other[i], gbps[i], pins[i], each, each * count[i], what[i]);
    }
    let tck = 2000.0 / 3200.0;
    let (cl, trcd, trp, burst) = (22, 22, 22, 4);
    println!("DDR4-3200 22-22-22, clock period {:.3} ns, burst of 8 = {} clocks", tck, burst);
    println!("  row open (hit):        {:3} clocks, {:6.2} ns", cl + burst, (cl + burst) as f64 * tck);
    println!("  bank idle (empty):     {:3} clocks, {:6.2} ns", trcd + cl + burst, (trcd + cl + burst) as f64 * tck);
    println!("  other row open (miss): {:3} clocks, {:6.2} ns", trp + trcd + cl + burst,
             (trp + trcd + cl + burst) as f64 * tck);
    let trc = 32.0 + trp as f64 * tck;
    println!("  one bank, random 64-byte lines: one per tRC = tRAS + tRP = {:.2} ns, {:.2} GB/s of the peak 25.6", trc,
             64.0 / trc);
}
