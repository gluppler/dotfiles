"""Charge, current, voltage, power and energy, and how long a battery lasts."""
ELECTRON = 1.602176634e-19  # charge on one electron, in coulombs


def energy_wh(capacity_mah, volts):
    """E = Q V, with the charge in ampere-hours."""
    return capacity_mah / 1000 * volts


def runtime_h(capacity_mah, current_ma):
    """t = Q / I_avg."""
    return capacity_mah / current_ma


amps = 0.001
print(f"1 mA is {amps / ELECTRON / 1e15:.3f} x 10^15 electrons a second")
coulombs, volts = 2.0, 5.0
print(f"{coulombs:.0f} C lifted through {volts:.0f} V gains {coulombs * volts:.0f} J")
watts = volts * 0.2
print(f"5 V at 200 mA is {watts:.2f} W; for an hour that is {watts * 3600:.0f} J, or {watts:.2f} Wh")
for mah, cell_v, loads in ((2000, 3.7, (200, 50, 10)), (220, 3.0, (10, 2, 1))):
    print(f"{mah} mAh at {cell_v:.1f} V holds {energy_wh(mah, cell_v):.2f} Wh")
    for ma in loads:
        print(f"  at {ma} mA it lasts about {runtime_h(mah, ma):.1f} h")
