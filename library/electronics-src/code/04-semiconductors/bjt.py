"""A bipolar transistor's currents, a saturated switch, and the gain of a common-emitter stage."""
VT = 0.02585  # thermal voltage near 27 C

beta, i_b = 150.0, 20e-6
i_c = beta * i_b
print(f"beta {beta:.0f} and I_B {i_b * 1e6:.0f} uA: I_C {i_c * 1e3:.2f} mA, I_E {(i_c + i_b) * 1e3:.2f} mA, "
      f"I_C / I_E {i_c / (i_c + i_b):.4f}")

# The page's switch: a 3.3 V pin through 1k drives the base; the collector feeds a red LED from 5 V.
v_in, r_b, r_c = 3.3, 1e3, 150.0
i_b = (v_in - 0.7) / r_b
i_c = (5.0 - 2.0 - 0.1) / r_c  # LED 2 V, saturated transistor 0.1 V
print(f"switch: I_B {i_b * 1e3:.2f} mA, I_C {i_c * 1e3:.2f} mA, forced gain {i_c / i_b:.1f}; "
      f"at beta 100 it needs only {i_c / 100 * 1e3:.3f} mA")
print(f"  for a forced gain of 10, R_B at most {(v_in - 0.7) / (i_c / 10):.0f} ohm")

for i_c in (0.1e-3, 1e-3, 5e-3):
    gm = i_c / VT
    r_c = 2.5 / i_c  # drops half of a 5 V supply at the operating point
    print(f"I_C {i_c * 1e3:.1f} mA: g_m {gm * 1e3:7.2f} mS, R_C {r_c:6.0f} ohm, A_v {-gm * r_c:.1f}")
print("  the gain is the voltage across R_C over V_T, whatever the current")
