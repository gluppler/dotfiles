"""Charlieplexing: n pins drive n (n - 1) LEDs, one between every ordered pair of pins. Each
step drives one pin high and one low and leaves the rest floating; the scan lights each LED
for 1/N of the time, so it needs N times the current to look as bright."""

n = 3
step = 0
for high in range(n):
    for low in range(n):
        if high != low:
            pins = ""
            for pin in range(n):
                pins += "1" if pin == high else "0" if pin == low else "z"
            print(f"step {step}: A B C = {pins[0]} {pins[1]} {pins[2]}, lighting the LED from {'ABC'[high]} to {'ABC'[low]}")
            step += 1
print("pins  LEDs   each lit  peak current for 1 mA average")
for n in (2, 3, 4, 5, 6, 8, 10):
    leds = n * (n - 1)
    print(f"{n:4d}  {leds:4d}  {100 / leds:7.2f}%  {leds:3d} mA" + (", more than a pin can give" if leds > 20 else ""))
for supply, vf, colour in ((3.3, 1.8, "red"), (5.0, 1.8, "red"), (5.0, 3.0, "blue")):
    words = "the floating pins' paths stay dark" if supply < 2 * vf else "two LEDs in series glow faintly"
    print(f"{supply:.1f} V with {colour:4s} LEDs at {vf:.1f} V: two in series need {2 * vf:.1f} V, so {words}")
