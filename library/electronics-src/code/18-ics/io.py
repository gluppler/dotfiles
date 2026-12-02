"""Two hazards at a chip's pins. Static: the human body model discharges 100 pF through 1.5 kohm into a pin,
a peak of V / (R + r) decaying with tau = (R + r) C; the on-chip clamp, of resistance r, carries it and
absorbs about I^2 r tau / 2. Ground bounce: an output charging C through V in a rise time tr draws a current
whose slope is at least 4 C V / tr^2, and N outputs switching together through a ground path of
inductance L lift the chip's ground by L N di/dt."""

c, r = 100e-12, 1500.0
for clamp in (1.0, 4.0):
    for volts in (2000.0, 4000.0, 8000.0):
        ip = volts / (r + clamp)
        tau = (r + clamp) * c
        print(f"HBM {volts / 1000:.0f} kV, clamp {clamp:.0f} ohm: peak {ip:.2f} A, tau {tau * 1e9:.0f} ns, pin "
              f"{ip * clamp:.1f} V past the rail, {ip * ip * clamp * tau / 2 * 1e6:.2f} uJ in the clamp")
cl, v = 15e-12, 3.3
print("ground bounce, outputs into 15 pF at 3.3 V; logic LOW is guaranteed only below 0.8 V")
for name, pins, lpin, tr in (("QFP, 4 ground pins of 5 nH", 4, 5e-9, 2e-9), ("QFN, 6 ground pins of 1.5 nH", 6, 1.5e-9, 2e-9),
                             ("BGA, 16 ground balls of 0.8 nH", 16, 0.8e-9, 2e-9),
                             ("QFP with edges slowed to 4 ns", 4, 5e-9, 4e-9)):
    didt = 4 * cl * v / (tr * tr)
    row = f"  {name:<31}"
    for n in (8, 16, 32):
        row += f"{n:4d} out {lpin / pins * n * didt:5.2f} V"
    print(row)
