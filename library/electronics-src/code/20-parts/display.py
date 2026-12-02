"""Feeding a display. A frame is width x height pixels of b bits, and redrawing it f times a second takes
w h b f bits per second. Small displays keep their own frame memory, take SPI and are sent only what changes;
larger ones are streamed continuously, over parallel RGB, LVDS, MIPI DSI or HDMI, with blanking time between
lines and frames that this program takes as 25 %. MIPI DSI carries up to four lanes, each here at 1 Gb/s."""
import math

print("  display               pixels    bits   frame KiB   SPI MHz for 30 fps   fps on 40 MHz SPI")
for name, w, h, b in (("0.96 in OLED, mono", 128, 64, 1), ("1.3 in TFT, RGB565", 240, 240, 16),
                      ("2.8 in TFT, RGB565", 320, 240, 16), ("4.3 in TFT, RGB888", 480, 272, 24),
                      ("7 in TFT, RGB888", 800, 480, 24)):
    bits = w * h * b
    size = f"{w}x{h}"
    print(f"  {name:<20}{size:>9}{b:6d}{bits / 8 / 1024:12.1f}{bits * 30 / 1e6:21.1f}{40e6 / bits:20.1f}")
print("streamed at 60 fps, RGB888, 25 % blanking")
print("  resolution   pixel clock MHz    Gb/s   DSI lanes")
for w, h in ((800, 480), (1280, 720), (1920, 1080), (2560, 1440), (3840, 2160)):
    clock = w * h * 60 * 1.25
    gbps = clock * 24 / 1e9
    lanes = math.ceil(gbps)
    size = f"{w}x{h}"
    print(f"  {size:<12}{clock / 1e6:16.2f}{gbps:8.3f}{lanes:12d}{'' if lanes <= 4 else '   beyond four: compress or use eDP'}")
