"""Reading resistor markings: colour bands, four or five of them with the last for tolerance; the
three- and four-digit codes on chip resistors, with R standing for the decimal point; and the
EIA-96 code, two digits for an E96 value and a letter for the multiplier."""
import math

COLOURS = ("black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "grey", "white")
TOLERANCES = (("brown", 1.0), ("red", 2.0), ("green", 0.5), ("blue", 0.25), ("violet", 0.1), ("grey", 0.05),
              ("gold", 5.0), ("silver", 10.0))
LETTERS = (("Z", -3), ("Y", -2), ("R", -2), ("X", -1), ("S", -1), ("A", 0), ("B", 1), ("H", 1), ("C", 2), ("D", 3),
           ("E", 4), ("F", 5))


def scaled(n, e):
    """n times 10 to the e, multiplying or dividing by an exact power of ten."""
    p = 1.0
    for _ in range(abs(e)):
        p = p * 10
    return n * p if e >= 0 else n / p


def show(v):
    """A resistance in ohm, kohm, Mohm or mohm to three significant figures."""
    if v == 0:
        return "0 ohm"
    if v >= 1e6:
        x, unit = v / 1e6, "Mohm"
    elif v >= 1e3:
        x, unit = v / 1e3, "kohm"
    elif v >= 1:
        x, unit = v, "ohm"
    else:
        x, unit = v * 1e3, "mohm"
    if x >= 100:
        return f"{x:.0f} {unit}"
    if x >= 10:
        return f"{x:.1f} {unit}"
    return f"{x:.2f} {unit}"


def percent(t):
    """A tolerance with no trailing zeros: 5, 0.5 or 0.25."""
    if t == math.floor(t):
        return f"{t:.0f}"
    if t * 10 == math.floor(t * 10):
        return f"{t:.1f}"
    return f"{t:.2f}"


for bands in (("brown", "black", "orange", "gold"), ("red", "red", "gold", "gold"), ("blue", "grey", "red", "silver"),
              ("orange", "orange", "black", "brown", "brown"), ("green", "blue", "black", "black", "brown")):
    n = 0
    for name in bands[:-2]:
        n = n * 10 + COLOURS.index(name)
    m = bands[-2]
    e = COLOURS.index(m) if m in COLOURS else (-1 if m == "gold" else -2)
    v = scaled(n, e)
    t = dict(TOLERANCES)[bands[-1]]
    print(f"{' '.join(bands)}: {show(v)} +/-{percent(t)}%, so {show(v * (1 - t / 100))} to {show(v * (1 + t / 100))}")

for code in ("103", "472", "1002", "2490", "4R7", "R010", "000", "01C", "68X", "44D"):
    if "R" in code[:-1]:
        point = code.index("R")
        n = int(code.replace("R", ""))
        v = scaled(n, -(len(code) - 1 - point))
        print(f"{code}: R marks the point: {show(v)}")
    elif code[-1].isalpha():
        index = int(code[:2])
        e = dict(LETTERS)[code[-1]]
        value = int(math.floor(100 * 10 ** ((index - 1) / 96) + 0.5))
        if e >= 0:
            factor = f"x{scaled(1, e):.0f}"
        else:
            factor = f"x{scaled(1, e):.{-e}f}"
        print(f"{code}: EIA-96, {code[:2]} is {value} and {code[-1]} is {factor}: {show(scaled(value, e))}")
    else:
        n, e = int(code[:-1]), int(code[-1])
        v = scaled(n, e)
        if v == 0:
            print(f"{code}: zero ohms, a jumper")
        else:
            words = "three" if len(code) == 3 else "four"
            print(f"{code}: {words} digits, {n} then {e} zeros: {show(v)}")
