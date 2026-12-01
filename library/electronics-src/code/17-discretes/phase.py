"""Phase control. A triac across the mains, fired some time after each zero crossing, conducts for
the rest of that half cycle and stops when its current falls through zero. Fired at the angle a (0 at
the crossing, pi at the end of the half cycle), a resistive load gets the fraction
1 - a / pi + sin(2 a) / (2 pi) of the full power, and the square root of that of the full rms voltage.
The delay after a crossing is a / (2 pi f). The hardware counts clocks from each zero-crossing pulse
and gives the triac's gate a short pulse when the count reaches the delay it is set to."""
import math


def fraction(a):
    return 1 - a / math.pi + math.sin(2 * a) / (2 * math.pi)


volts, hz, watts = 230.0, 50.0, 1000.0
print("a 1000 W heater on 230 V, 50 Hz:")
print("  angle     delay     power    rms")
for degrees in (0, 30, 60, 90, 120, 150):
    a = degrees * math.pi / 180
    share = fraction(a)
    print(f"  {degrees:4d} {a / (2 * math.pi * hz) * 1000:7.2f} ms {watts * share:7.1f} W {volts * math.sqrt(share):6.1f} V")
print("the angle for a given power, found by halving the interval:")
for want in (0.25, 0.5, 0.75):
    lo, hi = 0.0, math.pi
    for _ in range(60):
        mid = (lo + hi) / 2
        if fraction(mid) > want:
            lo = mid
        else:
            hi = mid
    print(f"  {want * 100:3.0f} %: {lo * 180 / math.pi:5.1f} degrees, {lo / (2 * math.pi * hz) * 1000:4.2f} ms after the crossing")
HALF, WIDTH, IDLE = 100, 3, 255
delays = (20, 50, 80)
count, gate, last = IDLE, 0, 0
print(f"a firing counter at 10 kHz, {HALF} clocks to each half cycle, the delay changed each half cycle:")
for clock in range(3 * HALF):
    zc = 1 if clock % HALF == 0 else 0
    delay = delays[clock // HALF]
    gate = 1 if delay <= count < delay + WIDTH else 0
    count = 0 if zc == 1 else (count + 1 if count != IDLE else IDLE)
    if gate == 1 and last == 0:
        start = clock % HALF
        a = start / HALF * math.pi
        print(f"  delay {delay:2d}: gate pulse {start:2d} clocks after the crossing, {start / HALF * 180:5.1f} degrees, "
              f"{fraction(a) * 100:4.1f} % power")
    last = gate
