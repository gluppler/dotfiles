"""How long an electrolytic capacitor lasts. A wet aluminium part's life doubles for every 10 C
cooler its core runs than its rating, L = L0 2^((T0 - T) / 10); a polymer part's grows tenfold for
every 20 C. Ripple current heats the core by I^2 ESR times the can's thermal resistance. Leakage
after a few minutes is specified as about 0.01 C V microamps, or 3 uA if that is more."""

L0, T0 = 2000.0, 105.0  # rated life in hours at the rated temperature, C
YEAR = 8766.0  # hours
print("2000 h at 105 C, wet aluminium against polymer:")
for t in (105.0, 85.0, 65.0, 45.0):
    wet = L0 * 2 ** ((T0 - t) / 10)
    polymer = L0 * 10 ** ((T0 - t) / 20)
    print(f"  core at {t:5.1f} C: wet {wet:9.0f} h ({wet / YEAR:5.1f} years), polymer {polymer:10.0f} h "
          f"({polymer / YEAR:6.1f} years)")
esr, theta, ambient = 0.1, 40.0, 65.0  # ohm, C per W from core to air, C
for amps in (0.5, 1.0, 1.5):
    rise = amps * amps * esr * theta
    life = L0 * 2 ** ((T0 - ambient - rise) / 10)
    print(f"{amps:.1f} A rms of ripple: core {rise:5.2f} C above {ambient:.0f} C air, wet life {life:7.0f} h "
          f"({life / YEAR:.1f} years)")
for c, v in ((470.0, 25.0), (100.0, 16.0), (10.0, 16.0)):
    leak = max(0.01 * c * v, 3.0)
    print(f"{c:5.0f} uF {v:2.0f} V: leakage up to {leak:6.1f} uA after a few minutes at rated voltage")
