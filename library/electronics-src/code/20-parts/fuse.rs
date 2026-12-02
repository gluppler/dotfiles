// Choosing a fuse. A fuse carries its rating only in a laboratory at 25 C. Makers advise loading it to about
// 75 % of the rating, and less when it is hot; this program takes a typical loss of 0.25 % of the rating per degree
// above 25 C. The rating is the load divided by both factors, rounded up to the next standard value. Switching on
// a capacitive load draws a surge, and a fuse melts on I^2 t, the integral of the current squared: a capacitor C
// charged from V through a resistance R takes V^2 C / (2 R). To survive that surge many thousands of times the
// fuse's melting I^2 t should be about five times larger. A resettable PTC fuse trips when its own heating lifts it
// to its switching temperature, so its hold current falls as the square root of the margin left, 125 C here.
fn main() {
    let ratings: [f64; 14] = [0.5, 0.63, 0.8, 1.0, 1.25, 1.6, 2.0, 2.5, 3.15, 4.0, 5.0, 6.3, 8.0, 10.0];
    println!("  load                  A   ambient C   factor   at least A   fuse A");
    let loads: [(&str, f64, i32); 4] = [("USB device", 0.5, 25), ("12 V fan board", 1.2, 50), ("motor driver", 3.0, 70),
                                        ("LED strip in a lamp", 4.0, 85)];
    for (name, amps, ambient) in loads {
        let factor = 0.75 * (1.0 - 0.0025 * (ambient - 25) as f64);
        let least = amps / factor;
        let mut pick = 0.0;
        for r in ratings {
            if pick == 0.0 && r >= least {
                pick = r;
            }
        }
        println!("  {:<20}{:4.1}{:12}{:9.3}{:13.3}{:9.2}", name, amps, ambient, factor, least, pick);
    }
    println!("switching on a capacitor");
    println!("  capacitor uF    V   R ohm   peak A   tau us   I2t A2s   fuse I2t at least");
    let caps: [(i32, f64, f64); 4] = [(100, 5.0, 0.5), (470, 12.0, 0.2), (1000, 24.0, 0.1), (2200, 48.0, 0.05)];
    for (cuf, v, r) in caps {
        let c = cuf as f64 * 1e-6;
        let i2t = v * v * c / (2.0 * r);
        println!("{:14}{:5.0}{:8.2}{:9.0}{:9.0}{:10.4}{:20.4}", cuf, v, r, v / r, r * c * 1e6, i2t, 5.0 * i2t);
    }
    println!("a PTC fuse holding 1.10 A at 25 C, switching at 125 C; it trips at about twice its hold current");
    println!("  ambient C   hold A   trip A");
    for t in [-20, 0, 25, 50, 70, 85] {
        let hold = 1.10 * ((125 - t) as f64 / 100.0).sqrt();
        println!("{:11}{:9.2}{:9.2}", t, hold, 2.0 * hold);
    }
}
