"""Will one logic family drive another? A HIGH arrives safely when the driver's guaranteed VOH is at least the
receiver's VIH, and a LOW when its VOL is at most the receiver's VIL. And the driver's highest output must not
exceed what the receiver's inputs may take: a pin without 5 V tolerance may see only its own supply plus about
0.3 V. ok: works; noH or noL: that level is not guaranteed; OVER: the driver can damage the input."""

fam = (("74LS, 5 V", "LS", 2.7, 0.5, 2.0, 0.8, 3.5, 5.5),
       ("74HC, 5 V", "HC", 4.4, 0.33, 3.5, 1.5, 5.0, 5.5),
       ("74HCT, 5 V", "HCT", 4.4, 0.33, 2.0, 0.8, 5.0, 5.5),
       ("74LVC, 3.3 V", "LVC33", 2.4, 0.4, 2.0, 0.8, 3.3, 5.5),
       ("MCU pin, 3.3 V", "MCU33", 2.9, 0.4, 2.31, 0.99, 3.3, 3.6),
       ("74LVC, 1.8 V", "LVC18", 1.35, 0.45, 1.17, 0.63, 1.8, 5.5),
       ("SoC pin, 1.8 V", "SoC18", 1.35, 0.45, 1.17, 0.63, 1.8, 2.1))
print("driver, down; receiver, across")
head = " " * 16
for f in fam:
    head += f"{f[1]:>7}"
print(head)
good = 0
for d in fam:
    row = f"{d[0]:<16}"
    for r in fam:
        if d[6] > r[7]:
            cell = "OVER"
        elif d[2] < r[4]:
            cell = "noH"
        elif d[3] > r[5]:
            cell = "noL"
        else:
            cell = "ok"
            good += 1
        row += f"{cell:>7}"
    print(row)
print(f"{good} of {len(fam) * len(fam)} pairs work directly")
for i, j in ((4, 1), (4, 2), (3, 4), (6, 4)):
    d, r = fam[i], fam[j]
    print(f"{d[0]} into {r[0]}: high margin {d[2] - r[4]:.2f} V, low margin {r[5] - d[3]:.2f} V")
