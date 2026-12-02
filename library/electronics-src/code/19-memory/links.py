"""How fast storage can move data. A link's payload rate is lanes x line rate x coding efficiency: 8b/10b coding
spends 10 line bits on every 8 data bits, 128b/130b only 130 on 128, and parallel buses such as SD and eMMC
spend nothing. Little's law ties throughput to waiting: operations per second = operations in flight /
latency, so a fast drive only reaches its rating when many requests are queued at once, and a single thread
reading one 4 KiB block at a time sees a fraction of it."""

print("link                        lanes  Gb/s per lane  coding    MB/s")
for name, lanes, rate, num, den, coding in (("SD UHS-I, SDR104", 4, 0.208, 1, 1, "none"),
                                             ("eMMC HS400", 8, 0.4, 1, 1, "none"),
                                             ("SATA III", 1, 6.0, 8, 10, "8b/10b"),
                                             ("USB 3.2 Gen 2", 1, 10.0, 128, 132, "128b/132b"),
                                             ("UFS 3.1, HS-G4", 2, 11.6, 8, 10, "8b/10b"),
                                             ("PCIe 3.0 x4", 4, 8.0, 128, 130, "128b/130b"),
                                             ("PCIe 4.0 x4", 4, 16.0, 128, 130, "128b/130b"),
                                             ("PCIe 5.0 x4", 4, 32.0, 128, 130, "128b/130b")):
    print(f"{name:<28}{lanes:5d}{rate:15.3f}  {coding:<9}{lanes * rate * num / den * 1000 / 8:7.0f}")
block, latency, most = 4096, 80e-6, 800000
print(f"NVMe drive, 4 KiB random reads, {latency * 1e6:.0f} us each, at most {most} per second")
print("  in flight  reads per second    MB/s  latency us")
for depth in (1, 4, 16, 32, 64, 128):
    iops = min(depth / latency, most)
    print(f"{depth:11d}{iops:18.0f}{iops * block / 1e6:8.1f}{depth / iops * 1e6:12.1f}")
card = 2e-3
print(f"SD card, {card * 1000:.0f} ms per 4 KiB read, one at a time: {1 / card:.0f} reads per second, "
      f"{block / card / 1e6:.2f} MB/s")
