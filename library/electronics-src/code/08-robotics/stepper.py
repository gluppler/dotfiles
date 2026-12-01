"""Servo pulses from a timer; stepper step angle and speed; the half-step coil sequence,
forwards and in full steps backwards; and microstepping currents."""
import math

HALF = (0b1000, 0b1100, 0b0100, 0b0110, 0b0010, 0b0011, 0b0001, 0b1001)  # coils A B /A /B


def tidy(x):
    """Rounding can leave a remainder such as -1e-16 where the answer is zero; show it as zero."""
    return 0.0 if abs(x) < 1e-9 else x


print("servo: a 1 MHz timer counting to 20000 gives the 20 ms period")
for width in (1000, 1250, 1500, 1750, 2000):  # microseconds
    print(f"  compare {width}: a {width / 1000:.3f} ms pulse, about {(width - 1500) * 90 / 1000:5.1f} degrees")
steps = 200
print(f"stepper: {steps} steps a revolution, {360 / steps:.1f} degrees a step")
for f_step, m in ((200, 1), (1000, 1), (1000, 16), (6400, 16)):
    print(f"  {f_step:4d} steps/s, m = {m:2d} microsteps: {60 * f_step / (steps * m):6.2f} rpm")
for k in range(8):
    print(f"half step {k}: A B /A /B = {HALF[k]:04b}, {'two coils' if k % 2 else 'one coil'}")
phase, words = 1, []
for _ in range(4):
    phase = (phase - 2) % 8  # full steps skip the one-coil states
    words.append(f"{HALF[phase]:04b}")
print("full steps backwards from 1100: " + " ".join(words))
for k in range(9):  # eighth steps from one full step to the next: 0 to 90 electrical degrees
    angle = k * 90 / 8
    ia, ib = math.cos(angle * math.pi / 180), math.sin(angle * math.pi / 180)  # at 1 A
    print(f"  microstep {k}: theta_e {angle:5.2f}, I_A {tidy(ia):.4f} A, I_B {ib:.4f} A, "
          f"|I| {math.sqrt(ia * ia + ib * ib):.4f} A")
