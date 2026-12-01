"""Power, derating and the voltage limit for thick-film chip resistors. Full power is allowed up to
70 C around the part, falling in a straight line to nothing at 155 C. Above the critical
resistance V^2 / P the working-voltage limit is reached before the power limit. Then five loads at
85 C, each given the smallest size that runs it at no more than half its derated power."""

SIZES = (("0402", 0.0625, 50), ("0603", 0.1, 75), ("0805", 0.125, 150), ("1206", 0.25, 200), ("2512", 1.0, 200))
KNEE, ZERO = 70.0, 155.0  # C: full power up to KNEE, none at ZERO


def derate(t):
    """The fraction of rated power allowed at ambient temperature t."""
    if t <= KNEE:
        return 1.0
    if t >= ZERO:
        return 0.0
    return (ZERO - t) / (ZERO - KNEE)


print("size  rated W  max V  critical R   allowed W at 85 C, 125 C")
for name, rated, vmax in SIZES:
    print(f"{name}  {rated:7.4f}  {vmax:5d}  {vmax * vmax / rated / 1e3:6.2f} kohm   {rated * derate(85):7.4f}, "
          f"{rated * derate(125):7.4f}")
ambient = 85.0
for volts, ohms in ((3.3, 10e3), (5.0, 330.0), (12.0, 1e3), (24.0, 2.2e3), (100.0, 220e3), (400.0, 10e6)):
    watts = volts * volts / ohms
    choice = ""
    for name, rated, vmax in SIZES:
        if choice == "" and watts <= 0.5 * rated * derate(ambient) and volts <= vmax:
            choice = name
            print(f"{volts:5.1f} V across {ohms:10.1f} ohm: {watts:.4f} W -> {name}, allowed "
                  f"{rated * derate(ambient):.4f} W and {vmax} V")
    if choice == "":
        print(f"{volts:5.1f} V across {ohms:10.1f} ohm: {watts:.4f} W, but {volts:.0f} V is over every size's "
              f"limit: use several in series or a high-voltage part")
