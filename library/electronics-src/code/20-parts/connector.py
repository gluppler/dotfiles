"""Current through cables and connectors. Copper's resistance is rho L / A, with rho = 1.72e-8 ohm m at 20 C,
and a wire of gauge n AWG has diameter 0.127 mm x 92^((36 - n) / 39). Each contact adds tens of milliohms. A
supply loses voltage on the way out and back, so a USB cable at 3 A drops a large part of 5 V; USB Power
Delivery raises the voltage, not the current, for more power, and the same loss becomes a small fraction.
Contacts in parallel share a current, but neighbours warm each other, so a connector's rating per contact
falls when many of them carry current."""
import math

rho = 1.72e-8
print("  AWG   diameter mm   area mm2   mohm per m")
loops = []
for n in (20, 24, 28, 32):
    d = 0.127 * 92 ** ((36 - n) / 39)
    a = math.pi * d * d / 4
    print(f"{n:5d}{d:14.3f}{a:11.4f}{rho / (a * 1e-6) * 1000:13.1f}")
    loops.append((n, 2 * rho / (a * 1e-6) + 4 * 0.030))
print("a 1 m USB cable: power and ground wires, and four contacts of 30 mohm")
print("  AWG   loop ohm   drop in V at 0.5 A   1.5 A     3 A     5 A")
for n, loop in loops[:3]:
    print(f"{n:5d}{loop:11.3f}{loop * 0.5:21.2f}{loop * 1.5:8.2f}{loop * 3.0:8.2f}{loop * 5.0:8.2f}")
loop = loops[1][1]
print("USB Power Delivery through the AWG 24 cable")
print("  contract      W   lost W   lost %")
for v, i in ((5.0, 3.0), (9.0, 3.0), (15.0, 3.0), (20.0, 3.0), (20.0, 5.0), (48.0, 5.0)):
    lost = i * i * loop
    print(f"  {v:3.0f} V {i:.0f} A{v * i:6.0f}{lost:9.2f}{lost / (v * i) * 100:9.1f}")
pins = math.ceil(10 / (3 * 0.7))
print(f"10 A on a 2.54 mm header rated 3 A a pin, 70 % when every pin carries current: {pins} pins each way")
