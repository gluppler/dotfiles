"""A one-variable Kalman filter on noisy readings of a slowly drifting value, as in the
figure: the estimate, its variance and gain, the gain it settles to, and a larger Q."""
import math

seed = 5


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


def kalman(readings, q, r):
    """The estimate, its variance and the gain after each reading."""
    x, p, out = 0.0, 1000.0, []
    for z in readings:
        p += q             # predict: the value may have drifted
        k = p / (p + r)    # gain: how far to trust the new reading
        x += k * (z - x)   # update: move towards it
        p *= 1 - k         # and become more certain
        out.append((x, p, k))
    return out


truth, readings = [], []
for n in range(120):
    truth.append(20 + 0.02 * n)
    readings.append(truth[n] + noise())
slow, fast = kalman(readings, 0.01, 1.0), kalman(readings, 0.1, 1.0)
# With R = 1, P after each update equals K, so the table shows the spread sqrt(P) instead.
print("                     Q = 0.01                   Q = 0.1")
print("  n  truth reading   estimate  sqrt P       K   estimate  sqrt P       K")
for n in (0, 1, 2, 4, 9, 19, 39, 79, 119):
    print(f"{n:3d} {truth[n]:6.2f} {readings[n]:7.2f}   {slow[n][0]:8.3f} {math.sqrt(slow[n][1]):7.3f} "
          f"{slow[n][2]:7.4f}   {fast[n][0]:8.3f} {math.sqrt(fast[n][1]):7.3f} {fast[n][2]:7.4f}")
raw = 0.0
for n in range(60, 120):
    raw += (readings[n] - truth[n]) * (readings[n] - truth[n])
print(f"readings: {math.sqrt(raw / 60):.3f} RMS off over the last 60")
for q, results in ((0.01, slow), (0.1, fast)):
    pm = (q + math.sqrt(q * q + 4 * q * 1.0)) / 2  # P^- once settled, from P^- = P^- R / (P^- + R) + Q
    error = 0.0
    for n in range(60, 120):
        error += (results[n][0] - truth[n]) * (results[n][0] - truth[n])
    print(f"Q = {q:.2f}: K settles to {results[-1][2]:.4f}, and (Q + sqrt(Q^2 + 4 Q R)) / 2 = P^- gives "
          f"{pm / (pm + 1.0):.4f}; {math.sqrt(error / 60):.3f} RMS off over the last 60")
