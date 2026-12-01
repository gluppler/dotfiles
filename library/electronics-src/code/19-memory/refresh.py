"""A DRAM cell is a capacitor Cs behind one transistor. Reading joins it to a bit line of capacitance Cb that was
precharged to VDD/2, and the charge shares: the bit line moves by (V_cell - VDD/2) Cs / (Cs + Cb), about a tenth
of a volt, which a sense amplifier detects and then drives to the full level, writing the cell back. Leakage
drains a stored 1, so every row must be refreshed before its signal falls below what the sense amplifier can
trust. A DDR4 chip refreshes all its rows with 8192 commands every 64 ms, one each tREFI, and each takes tRFC,
during which the chip can do nothing else; above 85 C leakage is faster and the rate doubles."""

vdd, cs = 1.2, 25.0
print(f"cell {cs:.0f} fF, VDD {vdd:.1f} V, bit line precharged to {vdd / 2:.1f} V")
print("  bit line / cell   signal for a 1, mV")
for ratio in (2, 4, 6, 10):
    print(f"{ratio:9d}{(vdd - vdd / 2) / (1 + ratio) * 1000:18.1f}")
need, ratio = 0.040, 4
vmin = vdd / 2 + need * (1 + ratio)
q = cs * (vdd - vmin)
print(f"a sense amplifier needing {need * 1000:.0f} mV with a {ratio}:1 bit line accepts a cell down to {vmin:.2f} V: "
      f"{q:.1f} fC may leak")
print("  leakage fA   retention ms")
for leak in (1, 10, 50, 150):
    print(f"{leak:10d}{q / leak * 1000:15.1f}")
base = q / 150 * 1000
print(f"the 150 fA cell, leakage doubling each 10 C: {base * 2.0:.1f} ms at 75 C, {base:.1f} ms at 85 C, "
      f"{base / 2.0:.1f} ms at 95 C")
print("refresh: 8192 commands per window; a 65536-row bank refreshes 8 rows each time")
print("  chip          window ms  tREFI ns  tRFC ns  busy %  busy above 85 C, %")
for name, window, trfc in (("DDR4 4 Gb", 64, 260), ("DDR4 8 Gb", 64, 350), ("DDR4 16 Gb", 64, 550),
                           ("DDR5 16 Gb", 32, 295), ("DDR5 32 Gb", 32, 410)):
    trefi = window * 1e6 / 8192
    print(f"  {name:<12}{window:10d}{trefi:10.3f}{trfc:9d}{trfc / trefi * 100:8.2f}{trfc / (trefi / 2) * 100:12.2f}")
