"""Setting a PLL. The reference is divided by M, the VCO runs at N times that, and the output is the VCO
divided by P: f_out = f_in N / (M P). The comparison frequency f_in / M and the VCO each have a working
range, so the search tries every M, N and P that keeps both in range and keeps the closest output. Ties go
to the smallest M: the highest comparison frequency gives the least jitter. All in whole kilohertz."""

fin = 25000
print("25 MHz crystal; f_in / M from 1 to 2 MHz, VCO from 100 to 432 MHz, P = 2, 4, 6 or 8")
for target in (168000, 180000, 100000, 72000, 133000, 147456):
    best = None
    for m in range(2, 64):
        if fin < 1000 * m or fin > 2000 * m:
            continue
        for n in range(50, 433):
            if fin * n < 100000 * m or fin * n > 432000 * m:
                continue
            for p in (2, 4, 6, 8):
                err = abs(fin * n - target * m * p)
                if best is None or err * best[1] * best[3] < best[0] * m * p:
                    best = (err, m, n, p)
    err, m, n, p = best
    out = fin * 1000.0 * n / (m * p)
    ppm = (out - target * 1000.0) / (target * 1000.0) * 1e6
    print(f"  {target / 1000:8.3f} MHz: M {m:2d}, N {n:3d}, P {p}: VCO {fin / 1000.0 * n / m:8.3f} MHz, "
          f"out {out / 1e6:10.6f} MHz, {ppm:8.1f} ppm")
