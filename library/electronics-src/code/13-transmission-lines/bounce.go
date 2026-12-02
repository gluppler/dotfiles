// A step launched into a line, bouncing between source and load: the lattice diagram as a loop.
package main

import (
	"fmt"
	"strings"
)

func gamma(r, z0 float64) float64 {
	return (r - z0) / (r + z0)
}

// bounce gives the far-end voltage after each arrival at the load: at 1, 3, 5, ... times the line delay.
func bounce(vs, rs, z0, rl float64, arrivals int) []float64 {
	gs, gl := gamma(rs, z0), gamma(rl, z0)
	wave := vs * z0 / (rs + z0) // the source sees Z0 until the first reflection returns
	vLoad, out := 0.0, make([]float64, 0, arrivals)
	for k := 0; k < arrivals; k++ {
		vLoad += wave * (1 + gl) // incident plus reflected, at the load
		wave *= gl * gs          // back to the source and reflected again
		out = append(out, vLoad)
	}
	return out
}

func main() {
	cases := []struct {
		name   string
		rs, rl float64
	}{
		{"unterminated (10 ohm driver, open end)", 10, 1e9},
		{"series-terminated (10 ohm driver + 40 ohm)", 50, 1e9},
		{"end-terminated (10 ohm driver, 50 ohm at the end)", 10, 50},
	}
	fmt.Println("3.3 V step into a 50 ohm line, 1 ns long; far-end voltage at 1, 3, 5, 7 and 9 ns:")
	for _, c := range cases {
		var volts []string
		for _, v := range bounce(3.3, c.rs, 50, c.rl, 5) {
			volts = append(volts, fmt.Sprintf("%.3f", v))
		}
		fmt.Printf("  %s: %s V\n", c.name, strings.Join(volts, " "))
	}
}
