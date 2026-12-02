"""PID control of three lags in a row, the plant 1/(s + 1)^3, as the graph on this page:
P, PI and PID gains, and the Ziegler-Nichols rule."""
import math


def simulate(kp, ki, kd, steps=2000, dt=0.01, low=-10.0, high=10.0):
    """The step response under PID control, as (t, y) pairs from t = 0."""
    integral, last = 0.0, None
    x = [0.0, 0.0, 0.0]
    out = [(0.0, 0.0)]
    for n in range(steps):
        error = 1.0 - x[2]
        # Differentiate the measurement, not the error: no kick when the setpoint jumps.
        rate = 0.0 if last is None else (x[2] - last) / dt
        last = x[2]
        trial = integral + ki * error * dt
        u = kp * error + trial - kd * rate
        if low < u < high:  # anti-windup: stop integrating while the output is pinned
            integral = trial
        u = max(low, min(high, u))
        x[0] += (u - x[0]) * dt
        x[1] += (x[0] - x[1]) * dt
        x[2] += (x[1] - x[2]) * dt
        out.append(((n + 1) * dt, x[2]))
    return out


def summary(name, kp, ki, kd):
    data = simulate(kp, ki, kd)
    final = data[-1][1]
    peak = max(v for _, v in data)
    rise = next(t for t, v in data if v >= 0.9 * final)
    settle = next((t for t, v in reversed(data) if abs(v - final) > 0.02 * final), 0.0)
    print(f"{name:3s} K_p {kp:.2f}, K_i {ki:.2f}, K_d {kd:.2f}: final {final:.3f}, peak {peak:.3f}, "
          f"90% at {rise:5.2f} s, within 2% after {settle:5.2f} s")
    return final


final = summary("P", 2.0, 0.0, 0.0)
print(f"    e_ss = 1 / (1 + K_p P(0)) = {1 / (1 + 2.0):.3f}, and 1 - final = {1 - final:.3f}")
summary("PI", 1.2, 0.5, 0.0)
summary("PID", 3.0, 0.7, 2.5)
ku, tu = 8.0, 2 * math.pi / math.sqrt(3)
kp, ti, td = 0.6 * ku, tu / 2, tu / 8
print(f"Ziegler-Nichols from K_u {ku:.0f}, T_u {tu:.3f} s: K_p {kp:.2f}, K_i {kp / ti:.3f}, K_d {kp * td:.3f}")
summary("Z-N", 4.8, 2.65, 2.18)
