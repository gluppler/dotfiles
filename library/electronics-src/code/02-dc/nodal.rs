//! Node analysis: stamp every part into G v = i, then solve by Gaussian elimination.

/// Gaussian elimination with partial pivoting; a and b are left unchanged.
fn solve(a: &[Vec<f64>], b: &[f64]) -> Vec<f64> {
    let n = b.len();
    let mut m: Vec<Vec<f64>> = (0..n).map(|r| [a[r].as_slice(), &[b[r]]].concat()).collect();
    for c in 0..n {
        let mut top = c;
        for r in c + 1..n {
            if m[r][c].abs() > m[top][c].abs() {
                top = r;
            }
        }
        m.swap(c, top);
        for r in c + 1..n {
            let k = m[r][c] / m[c][c];
            for j in c..=n {
                let above = m[c][j];
                m[r][j] -= k * above;
            }
        }
    }
    let mut x = vec![0.0; n];
    for r in (0..n).rev() {
        let mut s = m[r][n];
        for j in r + 1..n {
            s -= m[r][j] * x[j];
        }
        x[r] = s / m[r][r];
    }
    x
}

/// Node voltages, ground first. Resistors are (a, b, ohms); current sources are (a, b, amps),
/// taking current out of node a and pushing it into node b. Node 0 is ground.
fn nodal(nodes: usize, resistors: &[(usize, usize, f64)], sources: &[(usize, usize, f64)]) -> Vec<f64> {
    let mut g = vec![vec![0.0; nodes]; nodes];
    let mut i = vec![0.0; nodes];
    for &(a, b, ohms) in resistors {
        // Stamp: the conductance adds to both diagonal entries and subtracts from the two joining them.
        let cond = 1.0 / ohms;
        if a > 0 {
            g[a - 1][a - 1] += cond;
        }
        if b > 0 {
            g[b - 1][b - 1] += cond;
        }
        if a > 0 && b > 0 {
            g[a - 1][b - 1] -= cond;
            g[b - 1][a - 1] -= cond;
        }
    }
    for &(a, b, amps) in sources {
        if a > 0 {
            i[a - 1] -= amps;
        }
        if b > 0 {
            i[b - 1] += amps;
        }
    }
    [vec![0.0], solve(&g, &i)].concat()
}

fn currents(resistors: &[(usize, usize, f64)], v: &[f64]) {
    for (k, &(a, b, ohms)) in resistors.iter().enumerate() {
        println!("  R{} carries {:.4} mA from node {a} to node {b}", k + 1, (v[a] - v[b]) / ohms * 1e3);
    }
}

fn main() {
    // The page's circuit: 1 mA into node 1; R1 1k from node 1 to ground, R2 1k between the nodes,
    // R3 2k from node 2 to ground.
    let resistors = [(1, 0, 1e3), (1, 2, 1e3), (2, 0, 2e3)];
    let v = nodal(2, &resistors, &[(0, 1, 1e-3)]);
    println!("v1 = {:.4} V, v2 = {:.4} V", v[1], v[2]);
    currents(&resistors, &v);

    // A bridge: 10 mA into node 1, five resistors among three nodes.
    let bridge = [(1, 2, 1e3), (1, 3, 2e3), (2, 3, 3e3), (2, 0, 2e3), (3, 0, 1e3)];
    let v = nodal(3, &bridge, &[(0, 1, 10e-3)]);
    println!("bridge: v1 = {:.4} V, v2 = {:.4} V, v3 = {:.4} V", v[1], v[2], v[3]);
    currents(&bridge, &v);
}
