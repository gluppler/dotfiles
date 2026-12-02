"""SPI: the four modes, and one byte exchanged in mode 0. Each clock the controller sends a bit
on MOSI as the device sends one on MISO, so the two shift registers swap their contents."""

for mode in range(4):
    cpol, cpha = mode >> 1, mode & 1
    edge = ("rising" if cpol == 0 else "falling") if cpha == 0 else ("falling" if cpol == 0 else "rising")
    print(f"mode {mode}: CPOL {cpol}, CPHA {cpha}: the clock idles {'low' if cpol == 0 else 'high'}, "
          f"data is sampled on the {'first' if cpha == 0 else 'second'} edge, {edge}")
controller, device = 0xA5, 0x3C
print(f"before: controller {controller:08b}, device {device:08b}")
for k in range(8):
    mosi, miso = controller >> 7, device >> 7  # most significant bit first
    controller = (controller << 1 | miso) & 255
    device = (device << 1 | mosi) & 255
    print(f"clock {k + 1}: MOSI {mosi}, MISO {miso}: controller {controller:08b}, device {device:08b}")
print(f"at 10 MHz a byte takes {8 / 10e6 * 1e6:.1f} us, {10e6 / 8 / 1e6:.2f} MB/s at most")
