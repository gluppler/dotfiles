"""Driving a MOSFET's gate. Switching means delivering the gate charge Qg; the drain voltage swings while
the gate waits on its Miller plateau, for about Qgd / IG, and the driver spends Qg VDRV a cycle, so it
draws Qg VDRV f. In a half bridge one switch must be fully off before the other turns on: the dead time
must exceed the slowest turn-off, delay plus fall, less the quickest turn-on delay. The hardware makes
two gate signals from one PWM signal, turning each on only once the PWM has held its new level for DEAD
clocks, so the two are never on together."""
import math

qg, qgd, vdrv, vplat, rg, f = 40e-9, 12e-9, 10.0, 4.5, 5.0, 200e3
ig = (vdrv - vplat) / rg
t = qgd / ig
print(f"Qg {qg * 1e9:.0f} nC, Qgd {qgd * 1e9:.0f} nC, 10 V through 5 ohm: {ig:.2f} A on the plateau, "
      f"the drain swings in about {t * 1e9:.1f} ns")
print(f"the driver draws {qg * vdrv * f * 1000:.0f} mW at 200 kHz")
for v in (24.0, 48.0):
    print(f"  switching {v:.0f} V at 10 A: about {v * 10.0 * t * f:.2f} W in the transitions, on and off")
doff, tf, don = 40e-9, 20e-9, 10e-9
need = (doff + tf - don) * 1.3
print(f"turn-off delay 40 ns, fall 20 ns, turn-on delay 10 ns, 30 % margin: dead time {need * 1e9:.0f} ns, "
      f"{int(math.ceil(need / 10e-9))} clocks of 10 ns")
period, duty, dead = 24, 10, 3
history = [0] * dead
count, both, gaps = 0, 0, 0
hi_line, lo_line = "", ""
for step in range(48):
    pwm = 1 if count < duty else 0
    hi = 1 if pwm == 1 and min(history) == 1 else 0
    lo = 1 if pwm == 0 and max(history) == 0 else 0
    history = [pwm] + history[:-1]
    count = 0 if count == period - 1 else count + 1
    hi_line += "#" if hi else "."
    lo_line += "#" if lo else "."
    both += hi * lo
    gaps += (1 - hi) * (1 - lo)
print(f"two periods of 24 clocks, PWM high for 10, dead time {dead} clocks:")
print("  high side " + hi_line)
print("  low side  " + lo_line)
print(f"  clocks with both on: {both}; with both off: {gaps}")
