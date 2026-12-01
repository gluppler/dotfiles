"""Debouncing the button in the figure: the contact sampled every millisecond, and a new level
accepted only after five equal readings in a row."""

# The contact in tenths of a millisecond: (when it changed, the new level). 1 is released.
BOUNCE = ((0, 1), (50, 0), (54, 1), (59, 0), (61, 1), (68, 0), (70, 1), (73, 0),
          (250, 1), (253, 0), (258, 1), (260, 0), (264, 1))


def contact(ms):
    level = 1
    for when, value in BOUNCE:
        if when <= ms * 10:
            level = value
    return level


state, count = 1, 0
raw, clean, changes = "", "", []
for ms in range(41):
    sample = contact(ms)
    if sample == state:
        count = 0
    else:
        count += 1
        if count >= 5:  # five readings in a row that differ from the output: accept the new level
            state, count = sample, 0
            changes.append(ms)
    raw += str(sample)
    clean += str(state)
print("ms         0         10        20        30        40")
print("raw        " + raw)
print("debounced  " + clean)
print(f"pressed: the output falls at {changes[0]} ms, {changes[0] - 5} ms after the first bounce at 5 ms")
print(f"released: the output rises at {changes[1]} ms, {changes[1] - 25} ms after the contact opens at 25 ms")
raw_changes = clean_changes = 0
for k in range(1, 41):
    raw_changes += 1 if raw[k] != raw[k - 1] else 0
    clean_changes += 1 if clean[k] != clean[k - 1] else 0
print(f"level changes: {raw_changes} in the raw samples, {clean_changes} after debouncing")
