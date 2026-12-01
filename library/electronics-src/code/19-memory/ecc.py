"""A SEC-DED Hamming code: single error correcting, double error detecting. Eight data bits sit at positions 3, 5,
6, 7, 9, 10, 11 and 12 of a codeword; the check bit at position 1, 2, 4 or 8 makes even the parity of every
position with that bit set in its number. On reading, the XOR of the numbers of all positions holding a 1 is
the syndrome: zero if nothing changed, otherwise the number of the flipped bit. An overall parity bit at
position 0 tells one error (parity wrong) from two (parity right, syndrome not zero), which can be detected
but not corrected. A k-bit word needs r check bits with 2^r >= k + r + 1, plus the parity bit. The Verilog
modules secded_enc and secded_dec are the hardware: XOR trees."""

DATA = (3, 5, 6, 7, 9, 10, 11, 12)


def encode(d):
    c = 0
    for k, pos in enumerate(DATA):
        if d >> k & 1:
            c |= 1 << pos
    for p in (1, 2, 4, 8):
        bit = 0
        for i in range(1, 13):
            if i & p and c >> i & 1:
                bit ^= 1
        c |= bit << p
    bit = 0
    for i in range(1, 13):
        bit ^= c >> i & 1
    return c | bit


def decode(c):
    s = parity = 0
    for i in range(13):
        if c >> i & 1:
            parity ^= 1
            s ^= i
    if parity and s <= 12:
        c ^= 1 << s
        status = f"corrected bit {s}"
    elif parity:
        status = "uncorrectable"
    elif s:
        status = "double error"
    else:
        status = "ok"
    d = 0
    for k, pos in enumerate(DATA):
        d |= (c >> pos & 1) << k
    return d, s, parity, status


code = encode(0xA5)
print(f"data a5 -> codeword {code:013b} (bit 12 on the left)")
print("change                 codeword       syndrome  parity  result")
for name, flips in (("none", 0), ("bit 0, the parity bit", 1), ("bit 3, data bit 0", 1 << 3),
                    ("bit 8, a check bit", 1 << 8), ("bit 12, data bit 7", 1 << 12),
                    ("bits 3 and 5", 1 << 3 | 1 << 5), ("bits 1 and 2", 1 << 1 | 1 << 2)):
    d, s, parity, status = decode(code ^ flips)
    print(f"{name:<23}{code ^ flips:013b}{s:10d}{parity:8d}  {status}, data {d:02x}")
fixed = caught = 0
for d in range(256):
    c = encode(d)
    for i in range(13):
        if decode(c ^ 1 << i)[0] == d:
            fixed += 1
        for j in range(i + 1, 13):
            if decode(c ^ 1 << i ^ 1 << j)[3] == "double error":
                caught += 1
print(f"all 256 bytes: {fixed} of {256 * 13} single errors corrected, {caught} of {256 * 78} double errors detected")
print("data bits  check bits  codeword  overhead %")
for k in (8, 16, 32, 64, 128, 256):
    r = 1
    while 2 ** r < k + r + 1:
        r += 1
    print(f"{k:9d}{r + 1:12d}{k + r + 1:10d}{(r + 1) / k * 100:12.1f}")
