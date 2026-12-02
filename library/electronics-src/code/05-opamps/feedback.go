// Open-loop gain, what negative feedback makes of it, and the limits set by bandwidth and slew rate.
package main

import (
	"fmt"
	"math"
)

func main() {
	a, rail := 100000.0, 12.0
	for _, diff := range []float64{1e-6, 10e-6, 100e-6, 1e-3} {
		out := a * diff
		fmt.Printf("open loop, inputs %4.0f uV apart: A (v+ - v-) = %5.1f V, the output reaches %4.1f V\n", diff*1e6,
			out, math.Min(out, rail))
	}
	beta := 0.01
	for _, a := range []float64{1e3, 1e4, 1e5, 1e6} {
		gain := a / (1 + a*beta)
		fmt.Printf("A %7.0f with beta %.2f: closed-loop gain %.3f, %.3f%% short of 1 / beta\n", a, beta, gain,
			(1/beta-gain)*beta*100)
	}
	gbw := 1e6
	for _, gain := range []float64{1.0, 10.0, 100.0, 1000.0} {
		fmt.Printf("GBW 1 MHz at a gain of %4.0f: bandwidth %7.1f kHz\n", gain, gbw/gain/1e3)
	}
	vP := 5.0
	parts := []struct {
		name string
		slew float64
	}{{"LM358", 0.3e6}, {"MCP6002", 0.6e6}, {"NE5532", 9e6}, {"TL072", 13e6}}
	for _, p := range parts {
		fmt.Printf("%-8s at %4.1f V/us: a %.0f V peak sine is full size up to %6.1f kHz\n", p.name, p.slew/1e6, vP,
			p.slew/(2*math.Pi*vP)/1e3)
	}
}
