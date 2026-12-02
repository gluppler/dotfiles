"""A key matrix: keys and pins for each shape, the fewest pins for a number of keys, and the
scan of the figure's matrix with keys 0,0, 0,1 and 1,0 pressed, with a diode at each key and
without. A low level spreads from the driven row through pressed keys; without diodes it can
also spread back out of a row, and a key that is not pressed reads as pressed."""

for rows, columns in ((3, 3), (4, 4), (5, 12), (8, 8)):
    print(f"{rows} x {columns:2d}: {rows * columns:3d} keys on {rows + columns:2d} pins")
for keys in (16, 60, 104):
    best = 0
    for r in range(1, keys + 1):
        c = (keys + r - 1) // r
        if best == 0 or r + c < best:
            best, shape = r + c, (r, c)
    print(f"{keys:3d} keys need at least {best} pins, as {shape[0]} rows of {shape[1]}")

PRESSED = ((0, 0), (0, 1), (1, 0))


def columns_low(row, diodes):
    """Bit c set if column c reads low while `row` is driven low."""
    rows, cols, changed = 1 << row, 0, True  # the nets pulled low
    while changed:
        changed = False
        for r, c in PRESSED:
            if rows >> r & 1 and not cols >> c & 1:  # from the column through the key into the row
                cols |= 1 << c
                changed = True
            if not diodes and cols >> c & 1 and not rows >> r & 1:  # back out into another row
                rows |= 1 << r
                changed = True
    return cols


for diodes in (True, False):
    print("with a diode at each key:" if diodes else "without diodes:")
    for row in range(3):
        cols = columns_low(row, diodes)
        reads = ""
        keys = ""
        for c in range(3):
            reads += "0" if cols >> c & 1 else "1"
            if cols >> c & 1:
                keys += f" {row},{c}" + ("" if (row, c) in PRESSED else " (a ghost)")
        print(f"  row {row} low: columns read {reads}, keys{keys if keys else ' none'}")
