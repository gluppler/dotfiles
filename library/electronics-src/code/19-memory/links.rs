// How fast storage can move data. A link's payload rate is lanes x line rate x coding efficiency: 8b/10b coding
// spends 10 line bits on every 8 data bits, 128b/130b only 130 on 128, and parallel buses such as SD and eMMC
// spend nothing. Little's law ties throughput to waiting: operations per second = operations in flight /
// latency, so a fast drive only reaches its rating when many requests are queued at once, and a single thread
// reading one 4 KiB block at a time sees a fraction of it.
fn main() {
    let links: [(&str, f64, f64, f64, f64, &str); 8] = [
        ("SD UHS-I, SDR104", 4.0, 0.208, 1.0, 1.0, "none"),
        ("eMMC HS400", 8.0, 0.4, 1.0, 1.0, "none"),
        ("SATA III", 1.0, 6.0, 8.0, 10.0, "8b/10b"),
        ("USB 3.2 Gen 2", 1.0, 10.0, 128.0, 132.0, "128b/132b"),
        ("UFS 3.1, HS-G4", 2.0, 11.6, 8.0, 10.0, "8b/10b"),
        ("PCIe 3.0 x4", 4.0, 8.0, 128.0, 130.0, "128b/130b"),
        ("PCIe 4.0 x4", 4.0, 16.0, 128.0, 130.0, "128b/130b"),
        ("PCIe 5.0 x4", 4.0, 32.0, 128.0, 130.0, "128b/130b"),
    ];
    println!("link                        lanes  Gb/s per lane  coding    MB/s");
    for (name, lanes, rate, num, den, coding) in links {
        println!("{:<28}{:5.0}{:15.3}  {:<9}{:7.0}", name, lanes, rate, coding, lanes * rate * num / den * 1000.0 / 8.0);
    }
    let (block, latency, most): (f64, f64, f64) = (4096.0, 80e-6, 800000.0);
    println!("NVMe drive, 4 KiB random reads, {:.0} us each, at most {:.0} per second", latency * 1e6, most);
    println!("  in flight  reads per second    MB/s  latency us");
    for depth in [1.0, 4.0, 16.0, 32.0, 64.0, 128.0] {
        let iops = (depth / latency).min(most);
        println!("{:11.0}{:18.0}{:8.1}{:12.1}", depth, iops, iops * block / 1e6, depth / iops * 1e6);
    }
    let card = 2e-3;
    println!("SD card, {:.0} ms per 4 KiB read, one at a time: {:.0} reads per second, {:.2} MB/s", card * 1000.0,
             1.0 / card, block / card / 1e6);
}
