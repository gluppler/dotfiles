"""Resistors that measure. A platinum RTD follows the Callendar-Van Dusen equation,
R = R0 (1 + A T + B T^2), with C (T - 100) T^3 added below 0 C; above 0 C the quadratic solves back
for T. A strain gauge changes by dR / R = GF e, so little that it sits in a Wheatstone bridge: with
x = GF e a quarter bridge gives V x / (4 (1 + x / 2)), a half bridge V x / 2 and a full bridge V x."""
import math

R0, A, B, C = 100.0, 3.9083e-3, -5.775e-7, -4.183e-12  # Pt100 to IEC 60751


def pt(t):
    """The resistance of a Pt100 at t C."""
    r = 1 + A * t + B * t * t
    if t < 0:
        r = r + C * (t - 100) * t * t * t
    return R0 * r


def tidy(x):
    """No minus sign on a value that prints as 0.00."""
    return 0.0 if abs(x) < 0.005 else x


alpha = (pt(100) - pt(0)) / (100 * pt(0))
print(f"Pt100: alpha = (R100 - R0) / (100 R0) = {alpha:.6f} per C")
for t in (-40.0, 0.0, 25.0, 100.0, 200.0, 400.0):
    line = R0 * (1 + alpha * t)
    print(f"  {t:6.1f} C: {pt(t):8.3f} ohm; the straight line through 0 and 100 C gives {line:8.3f} ohm, "
          f"{tidy((line - pt(t)) / (alpha * R0)):5.2f} C out")
for r in (110.0, 150.0, 200.0):
    t = (-A + math.sqrt(A * A - 4 * B * (1 - r / R0))) / (2 * B)
    print(f"  {r:.1f} ohm is {t:.2f} C, and {t:.2f} C gives back {pt(t):.3f} ohm")
for amps in (1e-3, 5e-3):
    watts = amps * amps * pt(0)
    print(f"  {amps * 1e3:.0f} mA through it at 0 C: {watts * 1e3:.2f} mW, reading {watts * 1e3 * 0.2:.2f} C high "
          f"in a mount that warms it 0.2 C per mW")
gf, ohms, volts = 2.0, 350.0, 5.0
print(f"strain gauge, {ohms:.0f} ohm, gauge factor {gf:.1f}, bridge fed {volts:.0f} V; outputs in mV:")
for micro in (100, 500, 1000):
    x = gf * micro * 1e-6
    quarter = volts * x / (4 * (1 + x / 2))
    print(f"  {micro:4d} microstrain: dR {ohms * x:.3f} ohm; quarter {quarter * 1e3:.4f} "
          f"({(volts * x / 4 - quarter) / (volts * x / 4) * 100:.2f}% under the straight line), "
          f"half {volts * x / 2 * 1e3:.4f}, full {volts * x * 1e3:.4f}")
