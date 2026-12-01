// Feeding a display. A frame is width x height pixels of b bits, and redrawing it f times a second takes
// w h b f bits per second. Small displays keep their own frame memory, take SPI and are sent only what changes;
// larger ones are streamed continuously, over parallel RGB, LVDS, MIPI DSI or HDMI, with blanking time between
// lines and frames that this program takes as 25 %. MIPI DSI carries up to four lanes, each here at 1 Gb/s.
fn main() {
    println!("  display               pixels    bits   frame KiB   SPI MHz for 30 fps   fps on 40 MHz SPI");
    let panels: [(&str, i32, i32, i32); 5] = [("0.96 in OLED, mono", 128, 64, 1), ("1.3 in TFT, RGB565", 240, 240, 16),
                                              ("2.8 in TFT, RGB565", 320, 240, 16), ("4.3 in TFT, RGB888", 480, 272, 24),
                                              ("7 in TFT, RGB888", 800, 480, 24)];
    for (name, w, h, b) in panels {
        let bits = (w * h * b) as f64;
        let size = format!("{}x{}", w, h);
        println!("  {:<20}{:>9}{:6}{:12.1}{:21.1}{:20.1}", name, size, b, bits / 8.0 / 1024.0, bits * 30.0 / 1e6,
                 40e6 / bits);
    }
    println!("streamed at 60 fps, RGB888, 25 % blanking");
    println!("  resolution   pixel clock MHz    Gb/s   DSI lanes");
    for (w, h) in [(800, 480), (1280, 720), (1920, 1080), (2560, 1440), (3840, 2160)] {
        let clock = (w * h) as f64 * 60.0 * 1.25;
        let gbps = clock * 24.0 / 1e9;
        let lanes = gbps.ceil() as i32;
        let size = format!("{}x{}", w, h);
        println!("  {:<12}{:16.2}{:8.3}{:12}{}", size, clock / 1e6, gbps, lanes,
                 if lanes <= 4 { "" } else { "   beyond four: compress or use eDP" });
    }
}
