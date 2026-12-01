"""A 2:1 multiplexer from gates, a 4:1 multiplexer from three of them, and a 2-to-4 decoder."""


def mux2(s, d0, d1):
    """Y = not S . D0 + S . D1"""
    return ((1 - s) & d0) | (s & d1)


def mux4(s1, s0, d):
    """Two 2:1 multiplexers pick within each pair; a third picks the pair."""
    low = mux2(s0, d & 1, d >> 1 & 1)
    high = mux2(s0, d >> 2 & 1, d >> 3 & 1)
    return mux2(s1, low, high)


def decoder(a1, a0):
    """Exactly one output high: Y3 Y2 Y1 Y0 as a 4-bit number."""
    return (a1 & a0) << 3 | (a1 & (1 - a0)) << 2 | ((1 - a1) & a0) << 1 | ((1 - a1) & (1 - a0))


print("S D0 D1  Y")
for k in range(8):
    s, d0, d1 = k >> 2 & 1, k >> 1 & 1, k & 1
    print(f"{s}  {d0}  {d1}  {mux2(s, d0, d1)}")
d = 0b1011
for sel in range(4):
    print(f"4:1 with D3..D0 = {d:04b}, select {sel:02b}: Y = {mux4(sel >> 1, sel & 1, d)}")
for a in range(4):
    print(f"decoder input {a:02b}: Y3..Y0 = {decoder(a >> 1, a & 1):04b}")
