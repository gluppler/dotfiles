"""Choosing a fuse. A fuse carries its rating only in a laboratory at 25 C. Makers advise loading it to about
75 % of the rating, and less when it is hot; this program takes a typical loss of 0.25 % of the rating per degree
above 25 C. The rating is the load divided by both factors, rounded up to the next standard value. Switching on
a capacitive load draws a surge, and a fuse melts on I^2 t, the integral of the current squared: a capacitor C
charged from V through a resistance R takes V^2 C / (2 R). To survive that surge many thousands of times the
fuse's melting I^2 t should be about five times larger. A resettable PTC fuse trips when its own heating lifts it
to its switching temperature, so its hold current falls as the square root of the margin left, 125 C here."""
import math

RATINGS = (0.5, 0.63, 0.8, 1.0, 1.25, 1.6, 2.0, 2.5, 3.15, 4.0, 5.0, 6.3, 8.0, 10.0)
print("  load                  A   ambient C   factor   at least A   fuse A")
for name, amps, ambient in (("USB device", 0.5, 25), ("12 V fan board", 1.2, 50), ("motor driver", 3.0, 70),
                            ("LED strip in a lamp", 4.0, 85)):
    factor = 0.75 * (1 - 0.0025 * (ambient - 25))
    least = amps / factor
    pick = 0.0
    for r in RATINGS:
        if pick == 0.0 and r >= least:
            pick = r
    print(f"  {name:<20}{amps:4.1f}{ambient:12d}{factor:9.3f}{least:13.3f}{pick:9.2f}")
print("switching on a capacitor")
print("  capacitor uF    V   R ohm   peak A   tau us   I2t A2s   fuse I2t at least")
for cuf, v, r in ((100, 5.0, 0.5), (470, 12.0, 0.2), (1000, 24.0, 0.1), (2200, 48.0, 0.05)):
    c = cuf * 1e-6
    i2t = v * v * c / (2 * r)
    print(f"{cuf:14d}{v:5.0f}{r:8.2f}{v / r:9.0f}{r * c * 1e6:9.0f}{i2t:10.4f}{5 * i2t:20.4f}")
print("a PTC fuse holding 1.10 A at 25 C, switching at 125 C; it trips at about twice its hold current")
print("  ambient C   hold A   trip A")
for t in (-20, 0, 25, 50, 70, 85):
    hold = 1.10 * math.sqrt((125 - t) / 100)
    print(f"{t:11d}{hold:9.2f}{2 * hold:9.2f}")
