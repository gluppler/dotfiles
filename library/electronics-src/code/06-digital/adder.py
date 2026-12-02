"""Four-bit two's complement: a ripple-carry adder built from full adders, negation by
inverting and adding 1, overflow, and how far each carry ripples."""


def full_adder(a, b, cin):
    """S = A xor B xor C_in; C_out = A B + C_in (A xor B)."""
    return a ^ b ^ cin, (a & b) | (cin & (a ^ b))


def ripple(x, y):
    """Add two 4-bit numbers one bit at a time. Returns the sum and every bit's carry out."""
    carry, total, carries = 0, 0, 0
    for i in range(4):
        s, carry = full_adder(x >> i & 1, y >> i & 1, carry)
        total |= s << i
        carries |= carry << i
    return total, carries


def signed(x):
    """The top bit counts as -8."""
    return x - 16 if x & 8 else x


def longest_run(carries):
    """The most bits in a row that pass a carry on: the adder's delay, in carry delays."""
    best = run = 0
    for i in range(4):
        run = run + 1 if carries >> i & 1 else 0
        best = max(best, run)
    return best


for x in (0, 1, 5, 7, 8, 15):
    neg, _ = ripple(~x & 15, 1)  # invert every bit, then add 1 with the same adder
    print(f"{x:04b}: unsigned {x:2d}, signed {signed(x):2d}; negated {neg:04b} = {signed(neg):2d}")
for x, y in ((3, 4), (5, 3), (15, 1), (9, 12), (6, 10), (7, 9)):
    s, carries = ripple(x, y)
    overflow = (carries >> 2 & 1) ^ (carries >> 3 & 1)  # carry into the top bit differs from carry out
    print(f"{x:04b} + {y:04b} = {s:04b}: unsigned {x:2d} + {y:2d} = {s:2d} carry {carries >> 3 & 1}, "
          f"signed {signed(x):2d} + {signed(y):2d} = {signed(s):2d} overflow {overflow}, "
          f"carry chain {longest_run(carries)}")
for n in (4, 8, 16, 32, 64):
    print(f"{n:2d}-bit ripple adder at 200 ps per carry: {n * 200:5d} ps at worst")
