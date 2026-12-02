"""Batteries. A cell's capacity in ampere-hours times its average voltage is its energy. At high current a cell
delivers less: Peukert's law models this as t = H (C / (I H))^k, where the capacity C is rated over H hours and
k is a little above 1 for lithium cells and well above 1 for lead-acid. Every cell has an internal resistance,
so a load pulse drops its terminal voltage by I R; a coin cell of 10 to 30 ohm sags under a radio's 15 mA burst,
and a capacitor beside it, C = I t / dV, supplies the burst instead."""

print("  cell                   V   cutoff V    mAh       Wh   mass g   Wh/kg")
for name, v, cut, mah, g in (("CR2032 lithium coin", 3.0, 2.0, 225, 3.0), ("AA alkaline", 1.5, 0.9, 2500, 23.0),
                             ("AA NiMH", 1.2, 1.0, 2000, 26.0), ("18650 Li-ion", 3.6, 2.5, 3000, 47.0),
                             ("18650 LiFePO4", 3.2, 2.5, 1500, 41.0), ("12 V lead-acid", 12.0, 10.5, 7000, 2100.0)):
    wh = v * mah / 1000
    print(f"  {name:<20}{v:5.1f}{cut:11.1f}{mah:7d}{wh:9.3f}{g:9.0f}{wh / (g / 1000):8.1f}")
print("Peukert: running time and capacity actually delivered")
for name, cap, hours, k, loads in (("12 V 7 Ah lead-acid, rated over 20 h, k 1.25", 7.0, 20.0, 1.25,
                                    (0.35, 1.0, 3.5, 7.0)),
                                   ("3 Ah Li-ion, rated over 5 h, k 1.05", 3.0, 5.0, 1.05, (0.6, 1.5, 3.0, 6.0))):
    print(f"  {name}")
    print("    load A   hours   naive hours   Ah delivered")
    for amps in loads:
        t = hours * (cap / (amps * hours)) ** k
        print(f"{amps:10.2f}{t:8.2f}{cap / amps:14.2f}{amps * t:15.2f}")
print("a CR2032 under a 15 mA radio burst")
print("  internal ohm   sag V   fresh, at 3.0 V   half used, at 2.8 V")
for r in (10, 20, 30):
    sag = 0.015 * r
    print(f"{r:14d}{sag:8.2f}{3.0 - sag:18.2f}{2.8 - sag:22.2f}")
print(f"a capacitor carrying the 15 mA burst for 2 ms with 0.3 V sag: {0.015 * 0.002 / 0.3 * 1e6:.0f} uF")
