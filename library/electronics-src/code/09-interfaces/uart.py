"""UART timing: bit time and throughput, the baud-rate divisor from a 16 MHz clock and the
error it leaves, how far a receiver drifts by the stop bit, and the frame for the letter A."""

f_clk = 16e6
print("   baud   bit time  bytes/s  divisor  actual baud   error")
for baud in (9600, 19200, 57600, 115200, 1000000):
    divisor = int(f_clk / (16 * baud) + 0.5)  # the nearest whole divisor, with 16 samples a bit
    actual = f_clk / (16 * divisor)
    error = (actual - baud) / baud * 100
    print(f"{baud:7d} {1e6 / baud:7.2f} us  {baud / 10:7.0f}  {divisor:7d}  {actual:11.1f}  {error:5.2f}%")
for error in (0.16, 2.0, 3.55):
    print(f"{error:.2f}% off: by the middle of the stop bit the receiver samples {9.5 * error / 100:.3f} bits "
          f"from where it should")
print(f"at {0.5 / 9.5 * 100:.2f}% the sample leaves the stop bit altogether; edge detection and noise use up "
      f"much of that")
bits = [0] + [(0x41 >> k) & 1 for k in range(8)] + [1]  # start, D0 to D7, stop
print(f"0x41, the letter A, in 8N1 as sent: {bits[0]} {''.join(str(b) for b in bits[1:9])} {bits[9]}, "
      f"{10 / 115200 * 1e6:.1f} us at 115200 baud")
