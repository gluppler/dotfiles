"""Thevenin and Norton equivalents, maximum power transfer, and a real source's sag."""


def parallel(a, b):
    return a * b / (a + b)


vs, r1, r2 = 12.0, 6e3, 3e3        # a divider, seen from across the lower resistor
v_th = vs * r2 / (r1 + r2)         # the open-circuit voltage
r_th = parallel(r1, r2)            # with the source zeroed, the battery becomes a wire
i_n = v_th / r_th                  # the short-circuit current: the Norton source
print(f"12 V on 6k over 3k: V_th {v_th:.3f} V, R_th {r_th:.0f} ohm, I_N {i_n * 1e3:.3f} mA, "
      f"V_oc / I_sc {v_th / i_n:.0f} ohm")
for rl in (500.0, 1e3, 2e3, 4e3, 8e3):
    i = v_th / (r_th + rl)
    print(f"  load {rl:.0f} ohm: {i * rl:.3f} V, {i * 1e3:.3f} mA, {i * i * rl * 1e3:.3f} mW, "
          f"{rl / (r_th + rl) * 100:.0f}% efficient")
print(f"  the most power, at R_L = R_th: {v_th * v_th / (4 * r_th) * 1e3:.3f} mW")
for name, v_oc, r_int, amps in (("AA cell", 1.55, 0.15, 1.0), ("coin cell", 3.0, 15.0, 0.03)):
    print(f"{name}: {v_oc:.2f} V open, {r_int:.2f} ohm inside; at {amps * 1e3:.0f} mA it gives "
          f"{v_oc - amps * r_int:.3f} V")
v_oc, v, amps = 1.55, 1.40, 1.0
print(f"measured {v_oc:.2f} V open and {v:.2f} V at {amps:.1f} A: R_int = {(v_oc - v) / amps:.3f} ohm")
