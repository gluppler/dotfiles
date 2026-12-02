"""ADC steps and codes, and the quantisation noise of an ideal converter measured on a sine."""
import math

vref = 3.3
for bits in (8, 10, 12, 16):
    lsb = vref / 2 ** bits
    print(f"{bits:2d} bits: {2 ** bits:5d} steps, LSB {lsb * 1e3:8.4f} mV, ideal SNR {6.02 * bits + 1.76:5.1f} dB")
lsb = vref / 4096
for vin in (0.0, 1.0, 1.65, 3.2995):
    code = math.floor(vin / lsb + 0.5)
    print(f"12 bits, {vin:.4f} V in: code {code:4d}, reading back {code * lsb:.4f} V")
for bits in (4, 8, 12):
    # Quantise a full-scale sine, then compare the error's power with the signal's.
    top = 2 ** bits - 1
    signal = noise = 0.0
    for n in range(10000):
        x = (math.sin(2 * math.pi * 0.0123456789 * n) + 1) / 2 * top
        error = math.floor(x + 0.5) - x
        signal += (x - top / 2) * (x - top / 2)
        noise += error * error
    print(f"{bits:2d} bits on a sine: measured SNR {10 * math.log10(signal / noise):5.1f} dB, "
          f"6.02 N + 1.76 = {6.02 * bits + 1.76:5.1f} dB")
