"""A binary counter as a frequency divider, timed the way a logic analyser would,
and a shift register taking in a byte one bit per clock."""
period = 62.5  # ns: a 16 MHz clock
count, first, second = 0, [-1.0] * 8, [-1.0] * 8
for k in range(1, 513):  # clock edges at k * period
    last, count = count, (count + 1) % 256
    for bit in range(8):
        if not last >> bit & 1 and count >> bit & 1:  # this output rose
            if first[bit] < 0:
                first[bit] = k * period
            elif second[bit] < 0:
                second[bit] = k * period
for bit in range(8):
    print(f"Q{bit}: measured {1e6 / (second[bit] - first[bit]):8.3f} kHz, "
          f"f_clk / 2^{bit + 1} = {16e6 / 2 ** (bit + 1) / 1e3:8.3f} kHz")
shift, byte = 0, 0b10110010
for k in range(8):
    shift = (shift << 1 | byte >> (7 - k) & 1) & 255  # most significant bit first
    print(f"clock {k + 1}: in {byte >> (7 - k) & 1}, outputs {shift:08b}")
