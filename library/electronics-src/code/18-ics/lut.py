"""A lookup table is a tiny memory: a 4-input LUT holds 16 bits, and the inputs a3 a2 a1 a0 choose one of them,
so it makes any function of four inputs. The 16 bits, its INIT value, are the function's truth table, bit i
being the output for input i. A wider function needs a tree of LUTs: an n-input AND needs
ceil((n - 1) / 3) of them, since each LUT4 merges four signals into one. The Verilog module lut4 is the
hardware: a 16-to-1 multiplexer reading the INIT bits."""

funcs = (("AND4", lambda a: 1 if a == 15 else 0),
         ("XOR4", lambda a: (a ^ a >> 1 ^ a >> 2 ^ a >> 3) & 1),
         ("MAJ3", lambda a: 1 if (a & 1) + (a >> 1 & 1) + (a >> 2 & 1) >= 2 else 0),
         ("MUX2", lambda a: a >> 1 & 1 if a >> 2 & 1 else a & 1))
inits = []
for name, fn in funcs:
    init = 0
    for a in range(16):
        init |= fn(a) << a
    inits.append(init)
    print(f"{name}: INIT 16'h{init:04x}")
print("a3a2a1a0  AND4 XOR4 MAJ3 MUX2")
for a in range(16):
    bits = "".join(str(a >> b & 1) for b in (3, 2, 1, 0))
    print(f"  {bits}   " + "".join(f"{init >> a & 1:5d}" for init in inits))
for n in (4, 8, 16, 32, 64):
    print(f"LUT4s for an AND of {n} inputs: {(n - 1 + 2) // 3}")
