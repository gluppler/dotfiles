"""Choosing termination resistors, and what each one costs in current and power."""


def thevenin(vcc, vtt, z0):
    """Pull-up and pull-down whose parallel value is z0 and whose open voltage is vtt."""
    return z0 * vcc / vtt, z0 * vcc / (vcc - vtt)


vcc, z0, r_out, delay, clock = 3.3, 50.0, 15.0, 2e-9, 10e-9
print(f"{vcc} V driver with {r_out:.0f} ohm output resistance, {z0:.0f} ohm line, {delay * 1e9:.0f} ns long:")
print(f"  series: {z0 - r_out:.0f} ohm at the driver; no current once the line settles")
print(f"  end, to ground: {vcc / z0 * 1e3:.1f} mA and {vcc * vcc / z0 * 1e3:.1f} mW while high")
up, down = thevenin(vcc, vcc / 2, z0)
print(f"  Thevenin to {vcc / 2:.2f} V: {up:.0f} ohm up, {down:.0f} ohm down; "
      f"{vcc * vcc / down * 1e3:.1f} mW while driven, {vcc / 2 / z0 * 1e3:.1f} mA either way")
print(f"  RC, DC-balanced data: {z0:.0f} ohm, {vcc * vcc / (4 * z0) * 1e3:.1f} mW; "
      f"C at least {10 * clock / z0 * 1e9:.1f} nF (RC ten clock periods of {clock * 1e9:.0f} ns)")
print(f"  round trip {2 * delay * 1e9:.0f} ns: ringing is likely without termination "
      f"once that exceeds the rise time")
