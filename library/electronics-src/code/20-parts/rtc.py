"""Clock error. A clock whose crystal is off by e parts per million gains or loses e microseconds every second:
20 ppm is 1.7 seconds a day and ten minutes a year. A 32.768 kHz tuning-fork crystal runs fastest at its
turnover temperature, about 25 C, and slower on either side along a parabola, 0.034 ppm per degree squared. A
real-time clock can be trimmed digitally: in a window of 64 seconds, 2^21 cycles, a calibration value n makes
n of the seconds one cycle shorter, speeding the clock by n / 2^21, about 0.477 ppm a step. The Verilog module
is that divider; its testbench runs a copy scaled down to 16 cycles a second and 8-second windows."""

print("  error ppm   s per day   s per 30 days   min per year")
for ppm in (1, 5, 10, 20, 50, 100):
    day = ppm * 0.0864
    print(f"{ppm:11d}{day:12.3f}{day * 30:16.2f}{day * 365 / 60:15.2f}")
print("a 32.768 kHz tuning fork, turnover 25 C, 0.034 ppm per C squared")
print("  temperature C   slow by ppm   s per day")
for t in (-20, -10, 0, 10, 25, 40, 60, 85):
    slow = 0.034 * (t - 25) * (t - 25)
    print(f"{t:15d}{slow:14.2f}{slow * 0.0864:12.2f}")
step = 1e6 / 2097152
print(f"digital trim, n of every 64 seconds one cycle short: {step:.4f} ppm a step")
print("  slow by ppm    n   left ppm")
for slow in (3.0, 8.3, 21.25, 29.0):
    n = int(slow / step + 0.5)
    print(f"{slow:13.2f}{n:5d}{slow - n * step:11.3f}")
div, win, trim = 16, 8, 3
count, sec, cycles, lengths = 0, 0, 0, []
for _ in range(2 * div * win):
    cycles += 1
    last = div - 2 if sec < trim else div - 1
    if count == last:
        count = 0
        sec = 0 if sec == win - 1 else sec + 1
        lengths.append(cycles)
        cycles = 0
    else:
        count += 1
print(f"scaled down: {div} cycles a second, {win}-second windows, trim {trim}")
print("  second lengths: " + " ".join(str(n) for n in lengths))
print(f"  cycles per window: {sum(lengths[:win])} instead of {div * win}")
