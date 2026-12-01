"""Capacitors across the mains. An X2 capacitor between line and neutral keeps its charge when the
plug is pulled, so a bleeder resistor drains it: V(t) = V0 e^(-t / R C). The older rule of IEC
60950-1 was a time constant RC of at most 1 s. A Y2 capacitor from line to earth passes a leakage
current I = 2 pi f C V into the earth wire, which safety standards cap."""
import math

vrms, f, c = 230.0, 50.0, 470e-9
peak = vrms * math.sqrt(2)
print(f"230 V mains peaks at {peak:.1f} V; 470 nF of X2 carries {2 * math.pi * f * c * vrms * 1e3:.2f} mA "
      f"while plugged in, and needs R <= {1 / c / 1e6:.3f} Mohm for RC <= 1 s")
for r in (1.0e6, 2.0e6, 3.3e6):
    tau = r * c
    verdict = "meets" if tau <= 1.0 else "fails"
    print(f"  {r / 1e6:.1f} Mohm: RC {tau:.3f} s ({verdict} the rule), under 60 V after {tau * math.log(peak / 60):.2f} s,"
          f" {vrms * vrms / r * 1e3:.2f} mW wasted while plugged in")
print(f"  2.0 Mohm as two 1.0 Mohm in series: {peak / 2:.1f} V peak across each")
for cy in (1e-9, 2.2e-9, 4.7e-9):
    print(f"Y2 of {cy * 1e9:.1f} nF from line to earth: {2 * math.pi * f * cy * vrms * 1e6:6.1f} uA into the earth wire")
