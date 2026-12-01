"""Addressable LEDs: the 24 bits of one colour, green first, as the pulses on the data line;
then frame time, refresh rate and current for strings of different lengths, and the
brightness a supply allows."""

red, green, blue = 255, 128, 0  # orange
grb = green << 16 | red << 8 | blue
bits = ""
for k in range(23, -1, -1):
    bits += str(grb >> k & 1)
print(f"orange, red {red}, green {green}, blue {blue}, sent green first: {bits[0:8]} {bits[8:16]} {bits[16:24]}")
for k in range(2):
    high = 0.80 if bits[k] == "1" else 0.40  # us: a long pulse is a 1, a short one a 0
    print(f"bit {k} is a {bits[k]}: high {high:.2f} us, low {1.25 - high:.2f} us")
print(f"each bit takes 1.25 us, so one LED's colour takes {24 * 1.25:.2f} us")
print("  LEDs  frame (us)  frames/s  white  at 25%")
for leds in (8, 60, 144, 300):
    frame = 30 * leds + 50  # with the 50 us reset at the end
    print(f"{leds:6d}  {frame:10.1f}  {1e6 / frame:8.0f}  {leds * 0.06:5.2f} A  {leds * 0.06 / 4:5.2f} A")
print(f"a 2 A supply runs 60 LEDs at no more than {2 / (60 * 0.06) * 100:.1f}% brightness on white")
print(f"a 5 V LED needs {0.7 * 5:.1f} V for a 1 on its data input: 3.3 V logic is {0.7 * 5 - 3.3:.1f} V short")
