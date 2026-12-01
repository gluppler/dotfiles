// A touch pad charged through 1 Mohm: the time to reach the input threshold, t = R C ln(V / (V
// - V_th)), counted by a 40 MHz clock, for the pad alone and with fingers of different sizes;
// and how a higher threshold widens the gap.
package main

import (
	"fmt"
	"math"
)

func main() {
	r, period := 1e6, 25e-9 // ohms, and the clock
	pad := 10e-12           // farads, the pad alone
	thresholds := []float64{0.5, 0.7}
	words := []string{"half the supply", "a Schmitt input's 0.7 of the supply"}
	for j, threshold := range thresholds {
		fmt.Printf("threshold %s: ln(1 / (1 - %.1f)) = %.4f\n", words[j], threshold, math.Log(1/(1-threshold)))
		alone := int(r * pad * math.Log(1/(1-threshold)) / period)
		for _, finger := range []float64{0.0, 2e-12, 5e-12, 10e-12} {
			t := r * (pad + finger) * math.Log(1/(1-threshold))
			counts := int(t / period) // whole clock periods before the input reads high
			fmt.Printf("  %2.0f pF: %6.3f us, %3d counts, %3d more than alone\n", (pad+finger)*1e12, t*1e6, counts,
				counts-alone)
		}
	}
}
