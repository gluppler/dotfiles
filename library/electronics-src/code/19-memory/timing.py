"""DRAM speeds in cycles and in time. A DDR bus moves two transfers per clock, so the clock is half the transfer
rate and CAS latency CL cycles take CL x 2000 / rate nanoseconds; peak bandwidth is rate x bus width / 8.
Each generation doubled the rate while the latency in nanoseconds stayed near 14 ns. A read finds its row
already open (a hit: CL plus the burst), the bank idle (tRCD + CL + burst) or another row open (tRP + tRCD +
CL + burst). Random lines from one bank come no faster than one per row cycle, tRC."""

print("part          clock MHz  CL  latency ns  bus bits  peak GB/s")
for name, rate, cl, bits in (("DDR-400", 400, 3, 64), ("DDR2-800", 800, 5, 64), ("DDR3-1600", 1600, 11, 64),
                             ("DDR4-2400", 2400, 17, 64), ("DDR4-3200", 3200, 22, 64), ("DDR5-4800", 4800, 40, 64),
                             ("DDR5-6400", 6400, 52, 64)):
    print(f"{name:<12}{rate // 2:10d}{cl:5d}{cl * 2000 / rate:11.2f}{bits:10d}{rate * bits / 8000:11.1f}")
print("other DRAMs   Gb/s per pin  pins  GB/s per device  in a system")
for name, gbps, pins, n, what in (("LPDDR4X", 4.266, 16, 4, "phone, 4 channels"),
                                  ("LPDDR5", 6.4, 16, 4, "phone, 4 channels"),
                                  ("GDDR6", 16.0, 32, 8, "graphics card, 8 chips"),
                                  ("HBM2E", 3.2, 1024, 4, "accelerator, 4 stacks"),
                                  ("HBM3", 6.4, 1024, 5, "accelerator, 5 stacks")):
    each = gbps * pins / 8
    print(f"{name:<14}{gbps:12.3f}{pins:6d}{each:17.1f}  {each * n:.1f} GB/s, {what}")
tck = 2000 / 3200
cl = trcd = trp = 22
burst = 4
print(f"DDR4-3200 22-22-22, clock period {tck:.3f} ns, burst of 8 = {burst} clocks")
print(f"  row open (hit):        {cl + burst:3d} clocks, {(cl + burst) * tck:6.2f} ns")
print(f"  bank idle (empty):     {trcd + cl + burst:3d} clocks, {(trcd + cl + burst) * tck:6.2f} ns")
print(f"  other row open (miss): {trp + trcd + cl + burst:3d} clocks, {(trp + trcd + cl + burst) * tck:6.2f} ns")
trc = 32.0 + trp * tck
print(f"  one bank, random 64-byte lines: one per tRC = tRAS + tRP = {trc:.2f} ns, {64 / trc:.2f} GB/s of the peak 25.6")
