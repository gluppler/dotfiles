"""A quadrature decoder: the lookup table generated from the state sequence, a shaft turning
forwards then backwards with one missed edge, and speed from the count."""
import math

SEQUENCE = ((0, 0), (1, 0), (1, 1), (0, 1))  # A and B turning forwards: A leads B by a quarter cycle

# Previous AB in bits 3 and 2, new AB in bits 1 and 0: +1 forwards, -1 backwards, 0 otherwise.
step = [0] * 16
for k in range(4):
    a, b = SEQUENCE[k]
    na, nb = SEQUENCE[(k + 1) % 4]
    step[a << 3 | b << 2 | na << 1 | nb] = 1
    step[na << 3 | nb << 2 | a << 1 | b] = -1
print("step[16] = {" + ", ".join(str(v) for v in step) + "}")
# Ten edges forwards, six back, a jump of two places (an edge missed), and two more forwards.
moves = [1] * 10 + [-1] * 6 + [2] + [1] * 2
place, count, errors = 0, 0, 0
last = 0
for move in moves:
    place = (place + move) % 4
    a, b = SEQUENCE[place]
    now = a << 1 | b
    count += step[last << 2 | now]
    missed = (last ^ now) == 3  # both lines changed at once: the table cannot say which way
    errors += 1 if missed else 0
    print(f"{last:02b} -> {now:02b}: step {step[last << 2 | now]:2d}, count {count:2d}" + (", an edge missed" if missed else ""))
    last = now
print(f"errors: {errors}")
counts, dt = 1440, 0.01  # counts a revolution (360 lines, four edges each), and the sampling period
print(f"96 counts in 10 ms: omega = 2 pi dn / (N dt) = {2 * math.pi * 96 / (counts * dt):.3f} rad/s, "
      f"{96 / (counts * dt) * 60:.0f} rpm")
print(f"slowly, 3 counts in 10 ms reads {2 * math.pi * 3 / (counts * dt):.3f} rad/s; "
      f"timing 3.2 ms between edges reads {2 * math.pi / (counts * 0.0032):.3f} rad/s")
