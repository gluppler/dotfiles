"""An NTC thermistor in a divider read by a 12-bit ADC, as in the figure: resistance, voltage and
code at each temperature, the temperature read back through the beta equation, and the
resolution near room temperature."""
import math

r0, t0, beta, vref = 10e3, 298.15, 3950.0, 3.3  # 10k at 25 C, the thermistor on top, 10k below


def resistance(celsius):
    return r0 * math.exp(beta * (1 / (celsius + 273.15) - 1 / t0))


def temperature(code):
    """1/T = 1/T0 + ln(R/R0)/beta, from the middle of the ADC step."""
    v = (code + 0.5) * vref / 4096
    r = r0 * (vref - v) / v
    return 1 / (1 / t0 + math.log(r / r0) / beta) - 273.15


print("   C       R     V_out  code  read back")
for celsius in (-20, 0, 25, 50, 75, 100):
    r = resistance(celsius)
    v = vref * r0 / (r0 + r)
    code = int(v / vref * 4096)
    print(f"{celsius:4d} {r:9.1f}  {v:.4f}  {code:4d}  {temperature(code):7.2f}")
code = int(vref * r0 / (r0 + resistance(25)) / vref * 4096)
print(f"near 25 C one count is {temperature(code + 1) - temperature(code):.4f} degrees")
r = resistance(-20)
print(f"at -20 C the ADC sees {r * r0 / (r + r0):.0f} ohms of source: add the 100 nF capacitor")
