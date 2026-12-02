"""Noise margins of four logic families, and which family can safely drive which."""
# Name, short name, supply, V_IL max, V_IH min, V_OL max, V_OH min; all in millivolts.
FAMILIES = [
    ("TTL (74LS), 5 V", "74LS", 5000, 800, 2000, 500, 2700),
    ("CMOS (74HC), 5 V", "74HC", 5000, 1500, 3500, 100, 4400),
    ("LVCMOS, 3.3 V", "3.3V", 3300, 800, 2000, 400, 2400),
    ("LVCMOS, 1.8 V", "1.8V", 1800, 630, 1170, 450, 1350),
]
for name, _, _, vil, vih, vol, voh in FAMILIES:
    print(f"{name:16s}: NM_H = V_OH - V_IH = {voh - vih:4d} mV, NM_L = V_IL - V_OL = {vil - vol:4d} mV")
print("over: a higher supply than the input's; no: the levels do not meet")
for _, short, supply, _, _, vol, voh in FAMILIES:
    words = []
    for _, other, rail, vil, vih, _, _ in FAMILIES:
        if supply > rail:
            words.append(f"{other} over")
        elif voh >= vih and vol <= vil:
            words.append(f"{other} ok")
        else:
            words.append(f"{other} no")
    print(f"{short} drives: {', '.join(words)}")
