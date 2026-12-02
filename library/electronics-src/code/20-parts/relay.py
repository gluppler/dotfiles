"""A relay coil is an inductance L in series with a resistance R. At its rated voltage it draws V / R; once the
armature has pulled in it holds at well under that, and since a coil's power goes as the square of its voltage,
driving it with PWM after pull-in saves most of the power. When the driver turns off, the coil's current must
keep flowing somewhere. Through a plain diode it decays slowly, with time constant L / R, so the contacts open
late and slowly; a Zener in series with the diode lets the switch's voltage rise to V + Vz + Vd and stops the
current in t = (L / R) ln(1 + I R / (Vz + Vd)). The Verilog module is the driver: full on for the pull-in time,
then PWM; its testbench counts in clocks rather than milliseconds."""
import math

print("  coil      ohm     mA    mW   held by PWM at 40 %, mW")
for v, r in ((5.0, 70.0), (12.0, 400.0), (24.0, 1600.0)):
    print(f"  {v:4.0f} V{r:8.0f}{v / r * 1000:7.1f}{v * v / r * 1000:6.0f}{0.16 * v * v / r * 1000:12.1f}")
inductance, r, v = 0.5, 400.0, 12.0
i = v / r
tau = inductance / r
print(f"the 12 V coil, {inductance:.1f} H: {i * 1000:.0f} mA, L / R = {tau * 1000:.3f} ms")
print("  clamp                 switch sees V   current gone after ms")
for name, clamp in (("diode", 0.7), ("diode and 12 V Zener", 12.7), ("diode and 24 V Zener", 24.7),
                    ("diode and 33 V Zener", 33.7)):
    print(f"  {name:<22}{v + clamp:13.1f}{tau * math.log(1 + i * r / clamp) * 1000:24.3f}")
print(f"with no clamp, stopping {i * 1000:.0f} mA in 100 ns would take L dI/dt = {inductance * i / 100e-9:.0f} V; "
      "something breaks down first")
pull, period, high = 6, 5, 2
t, phase, drive, ons, drives = 0, 0, 0, "", ""
for cycle in range(26):
    on = 2 <= cycle < 22
    if not on:
        t, phase, drive = 0, 0, 0
    elif t < pull:
        t, drive = t + 1, 1
    else:
        drive = 1 if phase < high else 0
        phase = 0 if phase == period - 1 else phase + 1
    ons += "1" if on else "0"
    drives += str(drive)
print(f"driver: pull-in for {pull} clocks, then {high} of every {period}")
print("  on     " + ons)
print("  drive  " + drives)
