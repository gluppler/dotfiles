"""Potentiometers. A linear pot loaded by R_L gives x / (1 + x (1 - x) R_pot / R_L) of its input
instead of x. An audio (A) taper follows r(x) = (81^x - 1) / 80, a tenth at half travel. A digital
pot is a counter driving switches along a string of resistors: here an 8-bit one with an up/down
interface, starting at mid-scale and stopping at its ends, 10 kohm end to end, 75 ohm of wiper."""
import math

rp = 10e3
for rl in (10e3, 100e3):
    print(f"10 kohm linear pot into {rl / 1e3:.0f} kohm:")
    for x in (0.25, 0.5, 0.75):
        out = x / (1 + x * (1 - x) * rp / rl)
        print(f"  at {x:.2f} of its travel: {out:.4f} of the input instead of {x:.4f}, {(out - x) / x * 100:.1f}%")
print("audio taper, r(x) = (81^x - 1) / 80:")
for k in range(5):
    x = k / 4
    r = (81 ** x - 1) / 80
    if r == 0:
        print(f"  at {x:.2f} of its travel: 0, off")
    else:
        print(f"  at {x:.2f} of its travel: {r:.4f} of the input, {20 * math.log10(r):.2f} dB")
ends, wiper, steps = 10e3, 75.0, 256
code = steps // 2
print(f"digital pot, {steps} steps: from reset the code is {code}")
for up, count in ((False, 74), (True, 10), (True, 250), (False, 300), (True, 128)):
    for _ in range(count):
        if up and code < steps - 1:
            code += 1
        elif not up and code > 0:
            code -= 1
    word = "up" if up else "down"
    print(f"  {word:4s} {count:3d} pulses: code {code:3d}, wiper to B {code / steps * ends + wiper:8.1f} ohm, "
          f"wiper to A {(steps - code) / steps * ends + wiper:8.1f} ohm")
