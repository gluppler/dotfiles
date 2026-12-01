"""How a capacitor's build sets its value. An MLCC with n electrodes is n - 1 thin capacitors in
parallel, C = eps0 er A (n - 1) / d. Three parts worked out from their layer thickness and
dielectric constant, with the field each layer sees at rated voltage. Then aluminium oxide, grown
about 1.4 nm thick for every volt it is formed at, on foil etched to many times its flat area."""
import math

eps0 = 8.854e-12  # F/m
print("part                  er    d um  layers  stack mm  field at rating")
for name, target, er, d, area, metal, volts in (("100 pF C0G 0402", 100e-12, 30, 10.0, 0.18, 1.0, 50),
                                                  ("100 nF X7R 0402", 100e-9, 2500, 3.0, 0.18, 1.0, 16),
                                                  ("10 uF X5R 0603", 10e-6, 3500, 1.0, 0.72, 0.7, 6.3)):
    layer = eps0 * er * area * 1e-6 / (d * 1e-6)  # one dielectric layer; area in mm^2, d in um
    gaps = int(math.ceil(target / layer))
    stack = gaps * (d + metal) / 1000
    print(f"{name:20s} {er:5d}  {d:5.1f}  {gaps:6d}  {stack:8.3f}  {volts / d:5.2f} V/um")
er, nm = 9.8, 1.4  # aluminium oxide: dielectric constant, and thickness per formation volt
print("aluminium electrolytic foil, oxide formed at V_f:")
for formed, gain in ((10, 100), (35, 80), (100, 40), (450, 20)):
    d = formed * nm * 1e-9
    flat = eps0 * er * 1e-4 / d  # F per cm^2 of flat foil
    print(f"  V_f {formed:3d} V: oxide {d * 1e9:5.1f} nm, {flat * 1e9:7.2f} nF/cm2 flat, "
          f"{flat * gain * 1e6:6.3f} uF/cm2 etched to {gain}x the area")
