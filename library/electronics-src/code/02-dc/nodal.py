"""Node analysis: stamp every part into G v = i, then solve by Gaussian elimination."""


def solve(a, b):
    """Gaussian elimination with partial pivoting; a and b are left unchanged."""
    n = len(b)
    m = [a[r][:] + [b[r]] for r in range(n)]
    for c in range(n):
        top = c
        for r in range(c + 1, n):
            if abs(m[r][c]) > abs(m[top][c]):
                top = r
        m[c], m[top] = m[top], m[c]
        for r in range(c + 1, n):
            k = m[r][c] / m[c][c]
            for j in range(c, n + 1):
                m[r][j] -= k * m[c][j]
    x = [0.0] * n
    for r in range(n - 1, -1, -1):
        s = m[r][n]
        for j in range(r + 1, n):
            s -= m[r][j] * x[j]
        x[r] = s / m[r][r]
    return x


def nodal(nodes, resistors, sources):
    """Node voltages. Resistors are (a, b, ohms); current sources are (a, b, amps), taking
    current out of node a and pushing it into node b. Node 0 is ground."""
    g = [[0.0] * nodes for _ in range(nodes)]
    i = [0.0] * nodes
    for a, b, ohms in resistors:
        # Stamp: the conductance adds to both diagonal entries and subtracts from the two joining them.
        cond = 1 / ohms
        if a:
            g[a - 1][a - 1] += cond
        if b:
            g[b - 1][b - 1] += cond
        if a and b:
            g[a - 1][b - 1] -= cond
            g[b - 1][a - 1] -= cond
    for a, b, amps in sources:
        if a:
            i[a - 1] -= amps
        if b:
            i[b - 1] += amps
    return [0.0] + solve(g, i)


# The page's circuit: 1 mA into node 1; R1 1k from node 1 to ground, R2 1k between the nodes,
# R3 2k from node 2 to ground.
resistors = [(1, 0, 1e3), (1, 2, 1e3), (2, 0, 2e3)]
v = nodal(2, resistors, [(0, 1, 1e-3)])
print(f"v1 = {v[1]:.4f} V, v2 = {v[2]:.4f} V")
for k, (a, b, ohms) in enumerate(resistors):
    print(f"  R{k + 1} carries {(v[a] - v[b]) / ohms * 1e3:.4f} mA from node {a} to node {b}")

# A bridge: 10 mA into node 1, five resistors among three nodes.
bridge = [(1, 2, 1e3), (1, 3, 2e3), (2, 3, 3e3), (2, 0, 2e3), (3, 0, 1e3)]
v = nodal(3, bridge, [(0, 1, 10e-3)])
print(f"bridge: v1 = {v[1]:.4f} V, v2 = {v[2]:.4f} V, v3 = {v[3]:.4f} V")
for k, (a, b, ohms) in enumerate(bridge):
    print(f"  R{k + 1} carries {(v[a] - v[b]) / ohms * 1e3:.4f} mA from node {a} to node {b}")
