// Node analysis: stamp every part into G v = i, then solve by Gaussian elimination.
package main

import (
	"fmt"
	"math"
)

// part is a resistor (a, b, ohms) or a current source (a, b, amps) taking current out of a, into b.
type part struct {
	a, b  int
	value float64
}

// solve is Gaussian elimination with partial pivoting; a and b are left unchanged.
func solve(a [][]float64, b []float64) []float64 {
	n := len(b)
	m := make([][]float64, n)
	for r := range m {
		m[r] = append(append([]float64{}, a[r]...), b[r])
	}
	for c := 0; c < n; c++ {
		top := c
		for r := c + 1; r < n; r++ {
			if math.Abs(m[r][c]) > math.Abs(m[top][c]) {
				top = r
			}
		}
		m[c], m[top] = m[top], m[c]
		for r := c + 1; r < n; r++ {
			k := m[r][c] / m[c][c]
			for j := c; j <= n; j++ {
				m[r][j] -= k * m[c][j]
			}
		}
	}
	x := make([]float64, n)
	for r := n - 1; r >= 0; r-- {
		s := m[r][n]
		for j := r + 1; j < n; j++ {
			s -= m[r][j] * x[j]
		}
		x[r] = s / m[r][r]
	}
	return x
}

// nodal gives the node voltages, ground first. Node 0 is ground.
func nodal(nodes int, resistors, sources []part) []float64 {
	g := make([][]float64, nodes)
	for r := range g {
		g[r] = make([]float64, nodes)
	}
	i := make([]float64, nodes)
	for _, p := range resistors {
		// Stamp: the conductance adds to both diagonal entries and subtracts from the two joining them.
		cond := 1 / p.value
		if p.a > 0 {
			g[p.a-1][p.a-1] += cond
		}
		if p.b > 0 {
			g[p.b-1][p.b-1] += cond
		}
		if p.a > 0 && p.b > 0 {
			g[p.a-1][p.b-1] -= cond
			g[p.b-1][p.a-1] -= cond
		}
	}
	for _, s := range sources {
		if s.a > 0 {
			i[s.a-1] -= s.value
		}
		if s.b > 0 {
			i[s.b-1] += s.value
		}
	}
	return append([]float64{0}, solve(g, i)...)
}

func currents(resistors []part, v []float64) {
	for k, p := range resistors {
		fmt.Printf("  R%d carries %.4f mA from node %d to node %d\n", k+1, (v[p.a]-v[p.b])/p.value*1e3, p.a, p.b)
	}
}

func main() {
	// The page's circuit: 1 mA into node 1; R1 1k from node 1 to ground, R2 1k between the nodes,
	// R3 2k from node 2 to ground.
	resistors := []part{{1, 0, 1e3}, {1, 2, 1e3}, {2, 0, 2e3}}
	v := nodal(2, resistors, []part{{0, 1, 1e-3}})
	fmt.Printf("v1 = %.4f V, v2 = %.4f V\n", v[1], v[2])
	currents(resistors, v)

	// A bridge: 10 mA into node 1, five resistors among three nodes.
	bridge := []part{{1, 2, 1e3}, {1, 3, 2e3}, {2, 3, 3e3}, {2, 0, 2e3}, {3, 0, 1e3}}
	v = nodal(3, bridge, []part{{0, 1, 10e-3}})
	fmt.Printf("bridge: v1 = %.4f V, v2 = %.4f V, v3 = %.4f V\n", v[1], v[2], v[3])
	currents(bridge, v)
}
