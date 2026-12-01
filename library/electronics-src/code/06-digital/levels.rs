//! Noise margins of four logic families, and which family can safely drive which.

/// Name, short name, supply, V_IL max, V_IH min, V_OL max, V_OH min; all in millivolts.
const FAMILIES: [(&str, &str, i32, i32, i32, i32, i32); 4] = [
    ("TTL (74LS), 5 V", "74LS", 5000, 800, 2000, 500, 2700),
    ("CMOS (74HC), 5 V", "74HC", 5000, 1500, 3500, 100, 4400),
    ("LVCMOS, 3.3 V", "3.3V", 3300, 800, 2000, 400, 2400),
    ("LVCMOS, 1.8 V", "1.8V", 1800, 630, 1170, 450, 1350),
];

fn main() {
    for (name, _, _, vil, vih, vol, voh) in FAMILIES {
        println!("{name:16}: NM_H = V_OH - V_IH = {:4} mV, NM_L = V_IL - V_OL = {:4} mV", voh - vih, vil - vol);
    }
    println!("over: a higher supply than the input's; no: the levels do not meet");
    for (_, short, supply, _, _, vol, voh) in FAMILIES {
        let words: Vec<String> = FAMILIES
            .iter()
            .map(|&(_, other, rail, vil, vih, _, _)| {
                let word = if supply > rail {
                    "over"
                } else if voh >= vih && vol <= vil {
                    "ok"
                } else {
                    "no"
                };
                format!("{other} {word}")
            })
            .collect();
        println!("{short} drives: {}", words.join(", "));
    }
}
