"""Decoupling an IC. Supplying a step of current dI for a time dt while the rail falls by no more
than dV takes C >= dI dt / dV. The network must also stay below a target impedance Zt = k dV / dI;
n equal capacitors in parallel give n C and L / n, so n >= 2 L / (Zt tr) of them hold it under the
target up to 1 / (pi tr). Two different values in parallel resonate against each other between
their own resonances, at f = 1 / (2 pi sqrt((L1 + L2) C1 C2 / (C1 + C2))), where the impedance peaks."""
import math

pi = math.pi
rail, share, step, rise, settle = 1.0, 0.03, 4.0, 1e-9, 2e-6  # V, allowed droop, A, s, regulator response
droop = rail * share
print(f"a {step:.0f} A step on a {rail:.1f} V rail, held within {share * 100:.0f}% ({droop * 1000:.0f} mV):")
print(f"  for one {rise * 1e9:.0f} ns edge: C >= {step * rise / droop * 1e6:.3f} uF")
print(f"  until the regulator answers in {settle * 1e6:.0f} us: C >= {step * settle / droop * 1e6:.1f} uF of bulk")
zt = 2 * droop / step  # k = 2: about half the current of an edge lies below 1 / (pi tr)
ell = 1.25e-9  # each capacitor as mounted: its own ESL with its pads and vias
count = int(math.ceil(2 * ell / (zt * rise)))
print(f"  target {zt * 1000:.1f} mOhm up to {1 / (pi * rise) / 1e6:.0f} MHz: at least {count} capacitors of {ell * 1e9:.2f} nH")
print(f"plane pair of 3807 pF holds a 2 W, 1.8 V load within 5% for {3807e-12 * 0.05 * 1.8 * 1.8 / 2 * 1e9:.2f} ns")


def pair(fq, a, b):
    """|Z| of two branches, each C, L and R in series, in parallel: |Za Zb| / |Za + Zb|."""
    w = 2 * pi * fq
    (ca, la, ra), (cb, lb, rb) = a, b
    xa, xb = w * la - 1 / (w * ca), w * lb - 1 / (w * cb)
    return math.hypot(ra * rb - xa * xb, ra * xb + xa * rb) / math.hypot(ra + rb, xa + xb)


big, small, twin = (1e-6, 1e-9, 0.010), (10e-9, 1e-9, 0.010), (1e-6, 1e-9, 0.010)
for name, (c, l, r) in (("1 uF", big), ("10 nF", small)):
    print(f"{name} with 1 nH alone resonates at {1 / (2 * pi * math.sqrt(l * c)) / 1e6:.2f} MHz")
c1, l1, r1 = big
c2, l2, r2 = small
far = 1 / (2 * pi * math.sqrt((l1 + l2) * c1 * c2 / (c1 + c2)))
print(f"together they resonate against each other at {far / 1e6:.2f} MHz, where |Z| = {pair(far, big, small):.3f} Ohm")
print("    MHz   1 uF + 10 nF   1 uF + 1 uF")
for fq in (1e6, 3e6, 10e6, 20e6, 30e6, far, 40e6, 50e6, 100e6, 300e6):
    print(f"{fq / 1e6:7.2f}   {pair(fq, big, small):10.4f}   {pair(fq, big, twin):10.4f}")
