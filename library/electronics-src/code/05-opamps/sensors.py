"""A photodiode's transimpedance amplifier, and an instrumentation amplifier reading a load cell."""
rf, rail = 1e6, 3.3
for i_p in (10e-9, 100e-9, 1e-6, 5e-6):
    v = i_p * rf
    if v <= rail:
        print(f"photodiode {i_p * 1e9:5.0f} nA through 1M: {v:.3f} V")
    else:
        print(f"photodiode {i_p * 1e9:5.0f} nA through 1M: {v:.3f} V asked, clipped at {rail:.1f} V")
for rg in (49.4, 499.0, 5490.0):
    print(f"AD620 with R_G {rg:6.1f} ohm: gain {1 + 49.4e3 / rg:6.1f}")
sensitivity, excitation, capacity = 2e-3, 5.0, 10.0  # 2 mV/V load cell, 5 V across it, 10 kg full scale
gain = 1 + 49.4e3 / 499.0
for kg in (0.0, 2.5, 10.0):
    v_in = sensitivity * excitation * kg / capacity
    print(f"load cell at {kg:4.1f} kg: {v_in * 1e3:.3f} mV in, {v_in * gain:.4f} V out at gain {gain:.1f}")
