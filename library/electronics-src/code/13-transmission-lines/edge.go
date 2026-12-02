// How long is a rising edge, and how long can a trace be before it acts as a transmission line?
package main

import (
	"fmt"
	"math"
)

const c0 = 299792458.0 // speed of light in vacuum, m/s

// edge returns the delay per metre, the spatial length of the rising edge, and the longest lumped trace.
func edge(rise, erEff float64) (delay, length, lumped float64) {
	delay = math.Sqrt(erEff) / c0
	length = rise / delay
	return delay, length, length / 6
}

func main() {
	layers := []struct {
		name  string
		erEff float64
	}{{"outer", 3.0}, {"inner", 4.3}}
	for _, rise := range []float64{1e-9, 0.5e-9, 0.1e-9} {
		fmt.Printf("rise time %.0f ps: knee %.2f GHz, bandwidth %.2f GHz\n", rise*1e12, 0.5/rise/1e9, 0.35/rise/1e9)
		for _, l := range layers {
			delay, length, lumped := edge(rise, l.erEff)
			fmt.Printf("  %s layer: %.2f ps/mm, edge %.1f mm, lumped below %.1f mm\n",
				l.name, delay*1e9, length*1e3, lumped*1e3)
		}
	}
}
