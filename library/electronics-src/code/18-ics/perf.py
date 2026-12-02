"""How long a program takes: t = N CPI / f, the instruction count times the average clock cycles per
instruction over the clock frequency. The average CPI is each class's CPI weighted by its share of the
instructions. Amdahl's law: speeding up a fraction p of the work s times speeds up the whole only
1 / ((1 - p) + p / s), never more than 1 / (1 - p) however many cores share the work."""

mix = (("ALU", 0.50, 1.0), ("load and store", 0.30, 1.5), ("branch", 0.15, 2.0), ("multiply and divide", 0.05, 4.0))
cpi = 0.0
for _, share, c in mix:
    cpi += share * c
print(f"average CPI of the mix: {cpi:.2f}")
for name, share, c in mix:
    print(f"  {name}: {share * 100:.0f} % of instructions, {share * c / cpi * 100:.1f} % of the cycles")
n = 2.0e9
for name, f, c in (("core A at 1.5 GHz", 1.5e9, cpi), ("core B at 2.0 GHz, CPI 1.9", 2.0e9, 1.9),
                   ("core C at 1.2 GHz, CPI 1.1", 1.2e9, 1.1)):
    print(f"2 billion instructions on {name}: {n * c / f:.3f} s")
print("Amdahl's law, speed-up on n cores when a fraction p runs in parallel:")
print("     p       2       4       8      16      64    1024   limit")
for p in (0.50, 0.90, 0.95, 0.99):
    row = f"  {p:.2f}"
    for cores in (2, 4, 8, 16, 64, 1024):
        row += f" {1 / ((1 - p) + p / cores):7.2f}"
    print(row + f" {1 / (1 - p):7.1f}")
print(f"a loop taking 60 % of the time made 10 times faster: {1 / (0.4 + 0.6 / 10):.2f} times faster overall")
