"""How hot a chip runs. On a board in still air, T_J = T_A + theta_JA P, where theta_JA was measured on a
standard test board and only approximates yours. Measured from the top of a running package,
T_J = T_T + psi_JT P: psi_JT is small because most of the heat leaves through the board, not the top, so
using theta_JC there overstates the junction temperature. With a heatsink the path is
theta_JC + theta_CS + theta_SA."""

packages = (("SOT-23-5", 200.0), ("SOIC-8", 120.0), ("TSSOP-20", 85.0), ("LQFP-64", 50.0),
            ("QFN-32, pad soldered, vias", 30.0), ("BGA-256", 22.0))
ta, tmax = 50.0, 125.0
print("junction temperature in 50 C air; limit 125 C")
print("  package                       theta_JA    0.5 W    1.5 W   most power")
for name, theta in packages:
    row = f"  {name:<28}{theta:6.0f} C/W"
    for watts in (0.5, 1.5):
        tj = ta + theta * watts
        row += f" {tj:6.1f} C" if tj <= tmax else "  too hot"
    print(row + f" {(tmax - ta) / theta:7.2f} W")
tt, psi, thetajc, watts = 71.0, 0.6, 8.0, 2.5
print(f"top of a BGA at {tt:.1f} C losing {watts:.1f} W: junction {tt + psi * watts:.1f} C with psi_JT {psi:.1f}; "
      f"wrongly {tt + thetajc * watts:.1f} C with theta_JC {thetajc:.0f}")
jc, cs, sa, watts, ta = 3.0, 0.4, 8.0, 6.0, 40.0
print(f"6 W processor with a heatsink in 40 C air: {ta + watts * (jc + cs + sa):.1f} C; with a fan making theta_SA "
      f"3 C/W: {ta + watts * (jc + cs + 3.0):.1f} C")
