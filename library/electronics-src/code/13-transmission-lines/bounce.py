"""A step launched into a line, bouncing between source and load: the lattice diagram as a loop."""


def gamma(r, z0):
    return (r - z0) / (r + z0)


def bounce(vs, rs, z0, rl, arrivals):
    """Far-end voltage after each arrival at the load: at 1, 3, 5, ... times the line delay."""
    gs, gl = gamma(rs, z0), gamma(rl, z0)
    wave = vs * z0 / (rs + z0)      # the source sees Z0 until the first reflection returns
    v_load, out = 0.0, []
    for _ in range(arrivals):
        v_load += wave * (1 + gl)   # incident plus reflected, at the load
        wave *= gl * gs             # back to the source and reflected again
        out.append(v_load)
    return out


cases = (("unterminated (10 ohm driver, open end)", 10.0, 1e9),
         ("series-terminated (10 ohm driver + 40 ohm)", 50.0, 1e9),
         ("end-terminated (10 ohm driver, 50 ohm at the end)", 10.0, 50.0))
print("3.3 V step into a 50 ohm line, 1 ns long; far-end voltage at 1, 3, 5, 7 and 9 ns:")
for name, rs, rl in cases:
    volts = " ".join(f"{v:.3f}" for v in bounce(3.3, rs, 50.0, rl, 5))
    print(f"  {name}: {volts} V")
