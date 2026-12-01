// SPI: the four modes, and one byte exchanged in mode 0. Each clock the controller sends a bit
// on MOSI as the device sends one on MISO, so the two shift registers swap their contents.

fn main() {
    for mode in 0..4 {
        let (cpol, cpha) = (mode >> 1, mode & 1);
        let edge = match (cpol, cpha) {
            (0, 0) | (1, 1) => "rising",
            _ => "falling",
        };
        println!(
            "mode {}: CPOL {}, CPHA {}: the clock idles {}, data is sampled on the {} edge, {}",
            mode,
            cpol,
            cpha,
            if cpol == 0 { "low" } else { "high" },
            if cpha == 0 { "first" } else { "second" },
            edge
        );
    }
    let (mut controller, mut device) = (0xA5u32, 0x3Cu32);
    println!("before: controller {:08b}, device {:08b}", controller, device);
    for k in 0..8 {
        let (mosi, miso) = (controller >> 7, device >> 7); // most significant bit first
        controller = (controller << 1 | miso) & 255;
        device = (device << 1 | mosi) & 255;
        println!("clock {}: MOSI {}, MISO {}: controller {:08b}, device {:08b}", k + 1, mosi, miso, controller, device);
    }
    println!("at 10 MHz a byte takes {:.1} us, {:.2} MB/s at most", 8.0 / 10e6 * 1e6, 10e6 / 8.0 / 1e6);
}
