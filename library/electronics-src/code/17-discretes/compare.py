"""Which switch for 400 V? A MOSFET in conduction is a resistance, so its drop grows with current, and a
high-voltage silicon MOSFET's resistance is large and doubles or more when hot. An IGBT behaves like a
fixed drop and a small resistance, V0 + r I, as a diode does. Below the current I = V0 / (R - r) the
MOSFET loses less; above it, the IGBT. A silicon carbide MOSFET moves that crossing far up."""

v0, r = 0.8, 0.032  # 650 V IGBT, hot
si, sic = 0.099 * 2.2, 0.045 * 1.4  # 650 V MOSFETs, 25 C resistance times their rise at 125 C
print(f"hot resistances: silicon superjunction {si * 1000:.0f} mOhm, silicon carbide {sic * 1000:.0f} mOhm; "
      f"IGBT {v0:.1f} V + {r * 1000:.0f} mOhm")
print(f"the IGBT drops less above {v0 / (si - r):.1f} A against silicon, {v0 / (sic - r):.1f} A against SiC")
print("    A    drop: Si     SiC   IGBT     loss: Si     SiC    IGBT   least")
for amps in (3.0, 6.0, 12.0, 24.0, 50.0):
    ds, dc, di = amps * si, amps * sic, v0 + r * amps
    least = "Si" if ds <= dc and ds <= di else ("SiC" if dc <= di else "IGBT")
    print(f"{amps:5.0f} {ds:12.2f} {dc:7.2f} {di:6.2f} {amps * ds:13.1f} {amps * dc:7.1f} {amps * di:7.1f}   {least}")
