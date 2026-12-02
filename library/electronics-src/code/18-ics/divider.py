"""Dividing a clock by N with a 50 % duty cycle. A counter runs 0 to N - 1 on rising edges, and a flip-flop a
is high while the counter is below (N + 1) / 2. For even N that is half the cycles and a is the output. For
odd N, a is high half a clock too long, so a second flip-flop b copies a on falling edges and the output is
a AND b, which trims the extra half clock. The model steps through rising and falling edges in turn, as the
Verilog module oddiv does in hardware."""


def run(divide, steps):
    count, a, b, clk, out = 0, 1, 0, [], []
    for h in range(steps):
        if h % 2 == 0:
            count = 0 if count == divide - 1 else count + 1
            a = 1 if count < (divide + 1) // 2 else 0
        else:
            b = a
        clk.append(1 - h % 2)
        out.append(a & b if divide % 2 else a)
    return clk, out


steps = 30
clk, _ = run(2, steps)
print("clock      " + "".join("#" if v else "." for v in clk))
for divide in (2, 3, 5):
    _, out = run(divide, steps)
    high = sum(out[steps - 2 * divide:])
    print(f"divide {divide}   " + "".join("#" if v else "." for v in out) +
          f"  high {high} of {2 * divide} half clocks, the last period")
