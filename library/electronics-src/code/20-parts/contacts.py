"""Switch and relay contacts. A contact's resistance, tens of milliohms, warms it as I^2 R, and grows as the
contact wears. Opening a contact on an inductive load draws an arc, because the coil drives its current on
across the gap. A capacitor across the contact takes the current instead; to hold the voltage below V it must
store the coil's energy, C >= L I^2 / V^2. A resistor in series with it limits the current when the contact
next closes on the charged capacitor, R >= Vsupply / Iclose, but makes a step of I R when the contact opens, so
R <= V / I. Lamps and motors draw several times their running current when switched on, so a contact's rating
must cover the surge."""

print("  current A   30 mohm, mW   100 mohm when worn, mW")
for i in (0.1, 1.0, 5.0, 10.0):
    print(f"{i:11.1f}{i * i * 0.03 * 1000:14.1f}{i * i * 0.1 * 1000:24.1f}")
vmax = 300.0
print(f"an RC across the contact, keeping it below {vmax:.0f} V and the closing current below 1 A")
print("  load                  V     A   L mH   C at least uF   R from   R to, ohm")
for name, v, i, mh in (("solenoid valve", 24.0, 0.5, 50.0), ("contactor coil", 24.0, 0.2, 300.0),
                       ("motor brake", 48.0, 1.0, 100.0)):
    c = mh / 1000 * i * i / (vmax * vmax)
    print(f"  {name:<18}{v:4.0f}{i:6.1f}{mh:7.0f}{c * 1e6:16.3f}{v / 1.0:9.0f}{vmax / i:11.0f}")
print("  load, 2 A running   surge   surge A   on a 10 A resistive contact")
for name, k in (("heater", 1), ("motor", 6), ("tungsten lamp", 10)):
    surge = 2.0 * k
    print(f"  {name:<20}{k:4d}x{surge:10.0f}   {'within rating' if surge <= 10 else 'beyond rating'}")
