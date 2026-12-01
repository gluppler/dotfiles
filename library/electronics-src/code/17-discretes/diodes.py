"""Losses in diodes. Conducting, a diode behaves like a fixed drop V0 plus a small resistance r, so it
loses V0 Iavg + r Irms^2. A PN diode switched off while carrying current first conducts backwards
until its stored charge Qrr is swept out, roughly trr Irrm / 2, and in a converter that costs about
Qrr V f. A Schottky diode stores no charge but leaks far more, and its leakage roughly doubles for
every 10 C, which can run away when the diode is hot and the reverse voltage high."""
import math

iavg, duty = 2.0, 0.5
irms = iavg / math.sqrt(duty)  # 4 A pulses for half of each cycle
print(f"2 A average as 4 A pulses at half duty: rms {irms:.3f} A")
for name, v0, r in (("silicon rectifier  ", 0.75, 0.050), ("ultrafast silicon  ", 0.85, 0.060),
                    ("Schottky, 45 V     ", 0.35, 0.040), ("SiC Schottky, 650 V", 0.90, 0.150)):
    print(f"  {name} V0 {v0:.2f} V, r {r * 1000:3.0f} mOhm: {v0 * iavg + r * irms * irms:.2f} W")
v, f = 48.0, 100e3
print("recovery in a 48 V, 100 kHz converter:")
for name, trr, irrm in (("ultrafast, 35 ns", 35e-9, 1.6), ("fast, 200 ns    ", 200e-9, 3.0),
                        ("standard, 2 us  ", 2e-6, 4.0)):
    qrr = trr * irrm / 2
    print(f"  {name} Qrr {qrr * 1e9:6.1f} nC: {qrr * v * f:6.3f} W")
ir25, vr = 50e-6, 40.0
print("a 45 V Schottky at 40 V reverse, leaking 50 uA at 25 C:")
for t in (25, 50, 75, 100, 125):
    ir = ir25 * 2 ** ((t - 25) / 10)
    print(f"  {t:3d} C: {ir * 1e3:7.3f} mA, {ir * vr:6.3f} W")
