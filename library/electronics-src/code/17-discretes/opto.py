"""An optocoupler: an LED shining on a phototransistor across an insulating gap. The output current is
the LED current times the current transfer ratio, IC = CTR IF, and CTR varies widely from part to part,
falls as the LED ages and changes with temperature, so a design must work at the lowest. The pull-up
must be large enough that this lowest current still pulls the output low: RL >= (VCC - VOL) / (CTR IF).
A larger pull-up makes the phototransistor slower, so the speed is set by the datasheet's times at it."""

E24 = (1.0, 1.1, 1.2, 1.3, 1.5, 1.6, 1.8, 2.0, 2.2, 2.4, 2.7, 3.0, 3.3, 3.6, 3.9, 4.3, 4.7, 5.1, 5.6, 6.2,
       6.8, 7.5, 8.2, 9.1)


def above(x):
    """The smallest E24 value not below x."""
    d = 1.0
    while d * 10 <= x:
        d *= 10
    for v in E24:
        if v * d >= x:
            return v * d
    return 10 * d


vgpio, vf, want = 3.3, 1.2, 0.005
rled = above((vgpio - vf) / want)
iled = (vgpio - vf) / rled
print(f"LED from a 3.3 V pin at 5 mA: {rled:.0f} ohm, giving {iled * 1000:.2f} mA")
ctr, ageing, hot = 0.5, 0.7, 0.8
worst = ctr * ageing * hot
ic = worst * iled
print(f"CTR at least {ctr * 100:.0f} %, kept to {ageing * 100:.0f} % by an aged LED and {hot * 100:.0f} % when hot: "
      f"{worst * 100:.0f} %, {ic * 1000:.2f} mA")
vcc, vol = 5.0, 0.4
rl = above((vcc - vol) / ic)
print(f"pull-up to 5 V for 0.4 V low: at least {(vcc - vol) / ic:.0f} ohm, use {rl:.0f}")
ton, toff = 10e-6, 25e-6
print(f"turning on in {ton * 1e6:.0f} us and off in {toff * 1e6:.0f} us at that load: about "
      f"{1 / (ton + toff) / 1000:.1f} kbit/s at most")
