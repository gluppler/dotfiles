"""A quartz crystal is a mechanical resonator. Electrically it is a series branch, motional inductance Lm,
capacitance Cm and resistance ESR, beside the holder's capacitance C0. A Pierce oscillator loads it with two
capacitors in series and the board's stray capacitance, CL = C1 C2 / (C1 + C2) + Cstray, and the crystal runs
where it resonates with that load, a little above its series resonance: f = fs (1 + Cm / (2 (C0 + CL))). The
maker calibrates the frequency at one load, and any other load pulls it. The amplifier must overcome the ESR:
its transconductance must exceed gm_crit = 4 ESR (2 pi f)^2 (C0 + CL)^2, by five times as the usual rule. The
power lost in the ESR, the drive level, must stay within the crystal's rating; here the crystal sees 1 V peak."""
import math

E12 = (4.7, 5.6, 6.8, 8.2, 10.0, 12.0, 15.0, 18.0, 22.0, 27.0, 33.0, 39.0, 47.0)
stray = 4.5
print(f"Pierce oscillator, stray {stray:.1f} pF: C1 = C2 = 2 (CL - Cstray), then the nearest E12 value")
print("  crystal            CL pF  C1=C2 pF  E12 pF  CL got  error ppm  gm_crit uA/V  drive uW")
for name, f, cl, c0, cm, esr in (("32.768 kHz fork", 32768.0, 12.5, 1.3, 0.0025, 70000.0),
                                 ("8 MHz HC-49/S", 8e6, 20.0, 5.0, 0.015, 80.0),
                                 ("16 MHz 3.2x2.5", 16e6, 18.0, 3.0, 0.005, 40.0),
                                 ("25 MHz 2.5x2.0", 25e6, 9.0, 2.0, 0.004, 50.0),
                                 ("40 MHz 2.0x1.6", 40e6, 8.0, 1.5, 0.004, 60.0)):
    exact = 2 * (cl - stray)
    best = E12[0]
    for c in E12:
        if abs(c - exact) < abs(best - exact):
            best = c
    got = best / 2 + stray
    error = cm / 2 * (1 / (c0 + got) - 1 / (c0 + cl)) * 1e6
    w = 2 * math.pi * f
    load = (c0 + cl) * 1e-12
    gm = 4 * esr * w * w * load * load * 1e6
    irms = w * load / math.sqrt(2)
    print(f"  {name:<17}{cl:6.1f}{exact:10.1f}{best:8.1f}{got:8.2f}{error:11.2f}{gm:14.2f}{irms * irms * esr * 1e6:10.2f}")
print("the 16 MHz crystal, calibrated at 18 pF, under other loads")
print("  load pF   offset ppm   offset Hz")
for load in (10.0, 14.0, 18.0, 22.0, 26.0):
    ppm = 0.005 / 2 * (1 / (3.0 + load) - 1 / (3.0 + 18.0)) * 1e6
    print(f"{load:9.1f}{ppm:13.2f}{ppm * 16:12.1f}")
print(f"pulling at 18 pF: {0.005 / (2 * 21.0 * 21.0) * 1e6:.2f} ppm per pF")
w = 2 * math.pi * 16e6
gm = 4 * 40.0 * w * w * 21e-12 * 21e-12
for amp in (1.5e-3, 5e-3, 12e-3):
    margin = amp / gm
    print(f"an amplifier of {amp * 1000:.1f} mA/V gives the 16 MHz crystal a margin of {margin:.2f}: "
          f"{'enough' if margin >= 5 else 'too little'}")
