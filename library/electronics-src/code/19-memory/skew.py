"""Inside a DDR byte lane each data bit is captured by the lane's strobe, so the bits must arrive together. A bit
lasts one unit interval, UI = 1 / transfer rate; suppose the board may spend a tenth of it on differences
between the lengths of a lane's traces. Signals travel at c / sqrt(er_eff): about 6.7 ps per mm buried in FR-4
stripline (er 4.0) and 5.8 ps per mm on outer-layer microstrip (er_eff 3.0). The allowed difference in length is
the budget divided by the delay per mm; one whole bit is UI / delay long on the board."""

c = 0.299792458  # mm per ps
strip, micro = 4.0 ** 0.5 / c, 3.0 ** 0.5 / c
print(f"delay: stripline {strip:.3f} ps/mm, microstrip {micro:.3f} ps/mm; budget 10 % of a UI")
print("part        UI ps  budget ps  stripline mm  microstrip mm  mils  one bit, mm")
for name, rate in (("DDR3-1600", 1600), ("DDR4-2400", 2400), ("DDR4-3200", 3200), ("DDR5-4800", 4800),
                   ("DDR5-6400", 6400), ("LPDDR5-8533", 8533)):
    ui = 1e6 / rate
    budget = ui / 10
    print(f"{name:<11}{ui:7.2f}{budget:11.3f}{budget / strip:14.2f}{budget / micro:15.2f}{budget / strip / 0.0254:6.0f}"
          f"{ui / strip:13.1f}")
