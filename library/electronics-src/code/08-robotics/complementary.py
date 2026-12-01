"""Tilt from an IMU at 100 Hz: an accelerometer alone, a gyro alone, and the two fused by a
complementary filter, on simulated readings with noise and a gyro bias."""
import math

DT, ALPHA, BIAS = 0.01, 0.98, 1.5  # s, the filter weight, and the gyro's bias in degrees/s
seed = 11


def uniform():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed / 2147483648


def noise():
    """Roughly normal, with a standard deviation of 1: three uniform numbers added."""
    total = uniform()
    total += uniform()
    total += uniform()
    return (total - 1.5) * 2


def ease(t, a, b):
    u = min(max((t - a) / (b - a), 0.0), 1.0)
    return u * u * (3 - 2 * u)


def tilt(t):
    """The true tilt in degrees: up to 30, over to -20 and back to level."""
    return 30 * ease(t, 1, 2.5) - 50 * ease(t, 5, 6.5) + 20 * ease(t, 8, 9.5)


gyro = fused = 0.0
sq_accel = sq_fused = 0.0
print("   t  actual  accel   gyro  fused  (degrees)")
for n in range(1001):
    t = n * DT
    actual = tilt(t)
    rate = (tilt(t + DT) - actual) / DT + BIAS + 0.5 * noise()  # degrees/s
    ay = math.sin(actual * math.pi / 180) + 0.05 * noise()      # gravity, in g, with vibration
    az = math.cos(actual * math.pi / 180) + 0.05 * noise()
    accel = math.atan2(ay, az) * 180 / math.pi
    gyro += rate * DT
    fused = ALPHA * (fused + rate * DT) + (1 - ALPHA) * accel
    sq_accel += (accel - actual) * (accel - actual)
    sq_fused += (fused - actual) * (fused - actual)
    if n % 100 == 0:
        print(f"{t:4.1f} {actual:7.2f} {accel:6.2f} {gyro:6.2f} {fused:6.2f}")
print(f"accelerometer alone: {math.sqrt(sq_accel / 1001):.2f} degrees RMS off; gyro alone: drifted "
      f"{gyro - tilt(10.0):.2f} degrees; fused: {math.sqrt(sq_fused / 1001):.2f} degrees RMS off")
print(f"tau = alpha dt / (1 - alpha) = {ALPHA * DT / (1 - ALPHA):.3f} s")
