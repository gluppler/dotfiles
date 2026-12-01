"""Flash keeps a bit as charge trapped above a transistor's channel, which shifts the threshold voltage at
which the transistor turns on. Storing n bits in a cell needs 2^n threshold states in the same window, so the
spacing between states shrinks as window / (2^n - 1); each extra bit needs more read references, slower and
more careful programming, and tolerates fewer erase cycles. A drive's endurance, in terabytes written, is
capacity x erase cycles / write amplification. Drives hide spare blocks: a "1 TB" drive built from 1024 GiB of
flash keeps the difference for its own use."""

window = 6.0
cells = (("SLC", 1, 100000), ("MLC", 2, 10000), ("TLC", 3, 3000), ("QLC", 4, 1000))
print(f"threshold window {window:.1f} V")
print("cell  bits  states  read references  spacing mV  erase cycles")
for name, bits, cycles in cells:
    states = 2 ** bits
    print(f"{name:<4}{bits:6d}{states:8d}{states - 1:17d}{window / (states - 1) * 1000:12.0f}{cycles:14d}")
cap, waf, daily = 1000, 2.0, 50
print(f"a {cap} GB drive, write amplification {waf:.1f}, {daily} GB written a day")
print("cell  TB written  years  drive writes per day over 5 years")
for name, bits, cycles in cells:
    tbw = cap * cycles / waf / 1000
    print(f"{name:<4}{tbw:12.0f}{tbw * 1000 / daily / 365:7.1f}{tbw / (cap / 1000 * 365 * 5):12.2f}")
sd, cycles, waf = 32, 1000, 10.0
written = sd * cycles / waf
print(f"a {sd} GB TLC card, {cycles} cycles, small random writes amplified {waf:.0f} times: {written:.0f} GB in all")
for daily in (1, 10):
    print(f"  {daily} GB a day: {written / daily:.0f} days, {written / daily / 365:.1f} years")
raw = 1024 * 2 ** 30 / 1e9
print(f"1024 GiB of flash = {raw:.1f} GB; sold as 1000 GB, it keeps {(raw - 1000) / 1000 * 100:.2f} % spare")
