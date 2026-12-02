"""Every two-input gate's truth table, Boolean identities checked on every input,
and NOT, AND, OR and XOR built from NAND gates alone."""


def nand(a, b):
    return 1 - (a & b)


print("A B  AND OR XOR NAND NOR XNOR")
for a in (0, 1):
    for b in (0, 1):
        print(f"{a} {b}   {a & b}   {a | b}   {a ^ b}    {nand(a, b)}    {1 - (a | b)}    {1 - (a ^ b)}")

IDENTITIES = [
    ("A + 0 = A", lambda a, b, c: (a | 0) == a),
    ("A . 1 = A", lambda a, b, c: (a & 1) == a),
    ("A + not A = 1", lambda a, b, c: (a | (1 - a)) == 1),
    ("A . not A = 0", lambda a, b, c: (a & (1 - a)) == 0),
    ("A + A = A", lambda a, b, c: (a | a) == a),
    ("A + A B = A", lambda a, b, c: (a | (a & b)) == a),
    ("A + not A B = A + B", lambda a, b, c: (a | ((1 - a) & b)) == (a | b)),
    ("A (B + C) = A B + A C", lambda a, b, c: (a & (b | c)) == ((a & b) | (a & c))),
    ("not (A B) = not A + not B", lambda a, b, c: 1 - (a & b) == ((1 - a) | (1 - b))),
    ("not (A + B) = not A . not B", lambda a, b, c: 1 - (a | b) == ((1 - a) & (1 - b))),
]
for name, rule in IDENTITIES:
    holds = 0
    for k in range(8):
        holds += rule(k >> 2 & 1, k >> 1 & 1, k & 1)
    print(f"holds for {holds} of 8 inputs: {name}")

# NAND alone: NOT is a NAND with its inputs joined; the rest follow.
matches = [0, 0, 0, 0]
for k in range(4):
    a, b = k >> 1 & 1, k & 1
    t = nand(a, b)
    matches[0] += nand(a, a) == 1 - a
    matches[1] += nand(t, t) == a & b
    matches[2] += nand(nand(a, a), nand(b, b)) == a | b
    matches[3] += nand(nand(a, t), nand(b, t)) == a ^ b
for name, count in zip(("NOT from 1 NAND", "AND from 2 NANDs", "OR from 3 NANDs", "XOR from 4 NANDs"), matches):
    print(f"{name}: right on {count} of 4 inputs")
