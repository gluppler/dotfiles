"""PWM from a timer: the counter top for a frequency, the compare value for a duty cycle,
the average it delivers, and the RC filter that smooths it into a voltage."""
import math

f_clk, f_pwm, supply = 16e6, 20e3, 3.3
top = int(f_clk / f_pwm) - 1  # the counter runs from 0 to top, then starts again
print(f"{f_clk / 1e6:.0f} MHz clock, {f_pwm / 1e3:.0f} kHz PWM: count 0 to {top}, {top + 1} counts a period")
for duty in (0.10, 0.25, 0.50, 0.90):
    compare = int(duty * (top + 1) + 0.5)
    high = 0
    for count in range(top + 1):  # one period of the timer: the pin is high while count < compare
        high += 1 if count < compare else 0
    print(f"  D = {duty * 100:2.0f}%: compare {compare:3d}, high for {high:3d} of {top + 1} counts, "
          f"average {supply * high / (top + 1):.3f} V")
print(f"an 8-bit timer with a prescaler of 64: {f_clk / (64 * 256):.1f} Hz")
r, c = 10e3, 1e-6
for f in (1e3, 20e3):
    # Ripple of the RC-filtered 50% PWM, valid while RC is much longer than a period.
    print(f"RC filter 10k and 1 uF, cutoff {1 / (2 * math.pi * r * c):.1f} Hz: at {f / 1e3:2.0f} kHz the ripple is "
          f"about {supply * 0.25 / (f * r * c) * 1e3:7.3f} mV")
