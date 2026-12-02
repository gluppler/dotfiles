"""Charging a small LiPo cell through an MCP73831, whose PROG resistor sets the current,
I = 1000 V / R_PROG. Then a simple cell, a voltage rising in a straight line from 3.0 V empty
to 4.2 V full behind 1 ohm of resistance, charged a second at a time: constant current until
the charger's 4.2 V limit, then constant voltage until the current falls to a tenth."""

for r_prog in (2000, 4700, 6800, 10000, 20000):
    print(f"R_PROG {r_prog / 1000:4.1f} k: {1000 / r_prog * 1000:5.1f} mA")
capacity = 0.150         # Ah: a 150 mAh cell
target = capacity * 1.0  # 1C
print(f"for 1C on a {capacity * 1000:.0f} mAh cell: R_PROG = {1000 / target:.0f} ohms; fit 6.8k, "
      f"{1000 / 6800 * 1000:.1f} mA")
setting = 1000 / 6800
resistance = 1.0
soc, t, switched = 0.1, 0, 0
while True:
    ocv = 3.0 + 1.2 * soc  # the cell's own voltage
    current = setting
    if ocv + current * resistance > 4.2:  # the charger holds 4.2 V at the cell
        current = (4.2 - ocv) / resistance
        if switched == 0:
            switched = t
    if current < setting / 10:
        break
    if t % 600 == 0:
        print(f"{t // 60:3d} min: cell {ocv + current * resistance:.3f} V, {current * 1000:5.1f} mA, "
              f"{soc * 100:4.1f}% charged, {'constant current' if switched == 0 else 'constant voltage'}")
    soc += current / (capacity * 3600)  # one second's charge
    t += 1
print(f"constant voltage from {switched / 60:.1f} min; the current fell to a tenth at {t / 60:.1f} min, "
      f"{soc * 100:.1f}% charged")
