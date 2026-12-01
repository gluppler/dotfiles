"""I2C pull-ups: the smallest resistor a driver can pull low and the largest that still rises in
time, for each mode and bus capacitance; pull-ups in parallel; and the wired AND of
open-drain outputs."""
import math

print(f"0.8473 is ln(0.7 / 0.3) = {math.log(0.7 / 0.3):.4f}: rising from 30% to 70% takes R C ln(0.7 / 0.3)")
vdd, vol = 3.3, 0.4
for name, t_r, i_ol in (("standard", 1000e-9, 0.003), ("fast", 300e-9, 0.003), ("fast-mode plus", 120e-9, 0.020)):
    r_min = (vdd - vol) / i_ol
    for c_b in (50e-12, 100e-12, 200e-12, 400e-12):
        r_max = t_r / (0.8473 * c_b)
        verdict = "works" if r_max >= r_min else "too much capacitance"
        print(f"{name:14s} {c_b * 1e12:3.0f} pF: R from {r_min:4.0f} to {r_max:5.0f} ohms, {verdict}")
r_min = (vdd - vol) / 0.003
for words, conductance in (("three boards with 4.7k each", 3 / 4700), ("and a 2.2k on the main board", 3 / 4700 + 1 / 2200)):
    r = 1 / conductance
    print(f"{words}: {r:4.0f} ohms in parallel, {'fine' if r >= r_min else 'too strong'} for fast mode")
print("open drain: each output pulls low or lets go, and the pull-up raises the line")
for a in (0, 1):
    for b in (0, 1):  # 1: lets go
        print(f"  A {'lets go  ' if a else 'pulls low'}, B {'lets go  ' if b else 'pulls low'}: line {a & b}")
