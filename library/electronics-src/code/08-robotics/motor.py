"""A brushed DC motor from its constants: no-load speed, stall torque and current, the most
power; then speed, current, power and efficiency across the load with friction, the
best-efficiency point, and a gearbox."""
import math

V, R, K = 12.0, 2.0, 0.02  # volts, ohms, and k_e = k_t, in V s/rad or N m/A
I0 = 0.3                   # the no-load current, 5% of stall: friction inside the motor
w0, t_stall, i_stall = V / K, K * V / R, V / R
print(f"no-load speed V/k_e = {w0:.0f} rad/s, {w0 * 60 / (2 * math.pi):.0f} rpm")
print(f"stall: current V/R = {i_stall:.1f} A, torque k_t V/R = {t_stall:.3f} N m")
print(f"most power, at half the stall torque: tau_stall omega_0 / 4 = {t_stall * w0 / 4:.2f} W")
print("with friction, 0.3 A of the current turns nothing:")
print("  torque (N m)  speed (rpm)  current (A)  power (W)  efficiency")
for fraction in (0.0, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 0.9):
    tau = fraction * (t_stall - K * I0)  # output torque, as a fraction of what is left at stall
    i = tau / K + I0
    w = (V - i * R) / K
    print(f"  {tau:12.4f}  {w * 60 / (2 * math.pi):11.0f}  {i:11.3f}  {tau * w:9.3f}  {tau * w / (V * i) * 100:9.1f}%")
best, best_i = 0.0, 0.0
for n in range(5701):  # every milliamp from I_0 to stall
    i = I0 + n * 0.001
    efficiency = (K * i - K * I0) * ((V - i * R) / K) / (V * i)
    if efficiency > best:
        best, best_i = efficiency, i
print(f"peak efficiency {best * 100:.1f}% at {best_i:.3f} A; sqrt(I_0 I_stall) = {math.sqrt(I0 * i_stall):.3f} A")
n, eta = 30, 0.8  # gear ratio and gearbox efficiency
print(f"through {n}:1 gears at {eta * 100:.0f}%, half stall torque becomes {eta * n * t_stall / 2:.3f} N m "
      f"at {w0 / 2 / n * 60 / (2 * math.pi):.1f} rpm")
