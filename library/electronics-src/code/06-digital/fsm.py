"""A traffic light as a state machine, run from a 32-bit millisecond clock that wraps round."""
GREEN, YELLOW, RED = 0, 1, 2
NAMES = ("GREEN", "YELLOW", "RED")
NEXT = (YELLOW, RED, GREEN)
HOLD = (30000, 4000, 30000)  # milliseconds in each state

start = 2 ** 32 - 10000  # the clock wraps to 0 ten seconds in
state, since = GREEN, start
print(f"clock starts at {start}, ten seconds before it wraps")
for t in range(1, 140001):
    ms = (start + t) % 2 ** 32
    # Unsigned subtraction: the elapsed time stays right across the wrap.
    if (ms - since) % 2 ** 32 >= HOLD[state]:
        state, since = NEXT[state], ms
        print(f"after {t:6d} ms (clock {ms:10d}): {NAMES[state]}")
