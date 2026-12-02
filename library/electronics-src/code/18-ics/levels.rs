// Will one logic family drive another? A HIGH arrives safely when the driver's guaranteed VOH is at least the
// receiver's VIH, and a LOW when its VOL is at most the receiver's VIL. And the driver's highest output must not
// exceed what the receiver's inputs may take: a pin without 5 V tolerance may see only its own supply plus about
// 0.3 V. ok: works; noH or noL: that level is not guaranteed; OVER: the driver can damage the input.
struct Family {
    name: &'static str,
    tag: &'static str,
    voh: f64,
    vol: f64,
    vih: f64,
    vil: f64,
    top: f64,
    limit: f64,
}

const FAM: [Family; 7] = [
    Family { name: "74LS, 5 V", tag: "LS", voh: 2.7, vol: 0.5, vih: 2.0, vil: 0.8, top: 3.5, limit: 5.5 },
    Family { name: "74HC, 5 V", tag: "HC", voh: 4.4, vol: 0.33, vih: 3.5, vil: 1.5, top: 5.0, limit: 5.5 },
    Family { name: "74HCT, 5 V", tag: "HCT", voh: 4.4, vol: 0.33, vih: 2.0, vil: 0.8, top: 5.0, limit: 5.5 },
    Family { name: "74LVC, 3.3 V", tag: "LVC33", voh: 2.4, vol: 0.4, vih: 2.0, vil: 0.8, top: 3.3, limit: 5.5 },
    Family { name: "MCU pin, 3.3 V", tag: "MCU33", voh: 2.9, vol: 0.4, vih: 2.31, vil: 0.99, top: 3.3, limit: 3.6 },
    Family { name: "74LVC, 1.8 V", tag: "LVC18", voh: 1.35, vol: 0.45, vih: 1.17, vil: 0.63, top: 1.8, limit: 5.5 },
    Family { name: "SoC pin, 1.8 V", tag: "SoC18", voh: 1.35, vol: 0.45, vih: 1.17, vil: 0.63, top: 1.8, limit: 2.1 },
];

fn main() {
    println!("driver, down; receiver, across");
    let mut head = format!("{:16}", "");
    for f in FAM.iter() {
        head += &format!("{:>7}", f.tag);
    }
    println!("{}", head);
    let mut good = 0;
    for d in FAM.iter() {
        let mut row = format!("{:<16}", d.name);
        for r in FAM.iter() {
            let cell = if d.top > r.limit {
                "OVER"
            } else if d.voh < r.vih {
                "noH"
            } else if d.vol > r.vil {
                "noL"
            } else {
                good += 1;
                "ok"
            };
            row += &format!("{:>7}", cell);
        }
        println!("{}", row);
    }
    println!("{} of {} pairs work directly", good, FAM.len() * FAM.len());
    for (i, j) in [(4usize, 1usize), (4, 2), (3, 4), (6, 4)] {
        let (d, r) = (&FAM[i], &FAM[j]);
        println!("{} into {}: high margin {:.2} V, low margin {:.2} V", d.name, r.name, d.voh - r.vih, r.vil - d.vol);
    }
}
