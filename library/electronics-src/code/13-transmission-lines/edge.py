"""How long is a rising edge, and how long can a trace be before it acts as a transmission line?"""
import math

C0 = 299792458.0  # speed of light in vacuum, m/s


def edge(rise, er_eff):
    """Delay per metre, spatial length of the rising edge, and the longest lumped trace."""
    delay = math.sqrt(er_eff) / C0
    length = rise / delay
    return delay, length, length / 6


for rise in (1e-9, 0.5e-9, 0.1e-9):
    print(f"rise time {rise * 1e12:.0f} ps: knee {0.5 / rise / 1e9:.2f} GHz, "
          f"bandwidth {0.35 / rise / 1e9:.2f} GHz")
    for name, er_eff in (("outer", 3.0), ("inner", 4.3)):
        delay, length, lumped = edge(rise, er_eff)
        print(f"  {name} layer: {delay * 1e9:.2f} ps/mm, edge {length * 1e3:.1f} mm, "
              f"lumped below {lumped * 1e3:.1f} mm")
