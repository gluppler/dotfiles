// Antennas and range. A wave's length is c / f. A quarter-wave monopole over a ground plane is about lambda / 4,
// and a printed one on FR-4 is shorter, because part of its field is in the board: here by the square root of
// (1 + 4.4) / 2. Between two antennas in free space the received power follows the Friis formula, in decibels
// Pr = Pt + Gt + Gr - 20 log10(4 pi d / lambda), and the range is where that falls to the receiver's sensitivity
// less a fade margin. Obstacles near the straight line between them matter as well: the first Fresnel zone, of
// radius sqrt(lambda d1 d2 / d), should be mostly clear, which is why long links need tall masts.
use std::f64::consts::PI;

fn main() {
    let c = 299792458.0;
    println!("  band        lambda mm   quarter wave mm   printed on FR-4 mm");
    let bands: [(&str, f64); 5] = [("433 MHz", 433.92e6), ("868 MHz", 868e6), ("915 MHz", 915e6), ("2.4 GHz", 2.44e9),
                                   ("5.8 GHz", 5.8e9)];
    for (name, f) in bands {
        let lam = c / f * 1000.0;
        println!("  {:<10}{:11.1}{:18.1}{:21.1}", name, lam, lam / 4.0, lam / 4.0 / 2.7f64.sqrt());
    }
    println!("  distance m   free-space loss dB at 433.92 MHz   at 2.44 GHz");
    for d in [1, 10, 100, 1000] {
        let low = 20.0 * (4.0 * PI * d as f64 / (c / 433.92e6)).log10();
        let high = 20.0 * (4.0 * PI * d as f64 / (c / 2.44e9)).log10();
        println!("{:12}{:35.2}{:14.2}", d, low, high);
    }
    println!("range in free space, 2 dBi antennas at both ends, 10 dB fade margin");
    println!("  radio               Pt dBm   sensitivity dBm   allowed dB   range m");
    let radios: [(&str, f64, f64, f64); 4] = [("BLE 1 Mb/s", 2.44e9, 0.0, -95.0), ("Wi-Fi 54 Mb/s", 2.44e9, 17.0, -74.0),
                                              ("LoRa SF7 868 MHz", 868e6, 14.0, -123.0),
                                              ("LoRa SF12 868 MHz", 868e6, 14.0, -137.0)];
    for (name, f, pt, sens) in radios {
        let allowed = pt + 2.0 + 2.0 - (sens + 10.0);
        let d = c / f / (4.0 * PI) * 10f64.powf(allowed / 20.0);
        println!("  {:<20}{:6.0}{:18.0}{:13.0}{:10.0}", name, pt, sens, allowed, d);
    }
    println!("  link                 distance m   Fresnel radius at midpoint m");
    let links: [(&str, f64, f64); 4] = [("2.44 GHz", 2.44e9, 100.0), ("2.44 GHz", 2.44e9, 1000.0),
                                        ("868 MHz", 868e6, 1000.0), ("868 MHz", 868e6, 10000.0)];
    for (name, f, d) in links {
        println!("  {:<20}{:11.0}{:30.2}", name, d, (c / f * (d / 2.0) * (d / 2.0) / d).sqrt());
    }
}
