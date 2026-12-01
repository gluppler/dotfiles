// Inverting, non-inverting, summing and difference amplifiers, with ideal op-amps.
package main

import (
	"fmt"
	"math"
)

// tidy shows a rounding remainder such as -2e-15, where the answer is zero, as zero.
func tidy(x float64) float64 {
	if math.Abs(x) < 1e-9 {
		return 0
	}
	return x
}

func inverting(v, rf, rin float64) float64 { return -rf / rin * v }

func noninverting(v, rf, rg float64) float64 { return (1 + rf/rg) * v }

func difference(v1, v2, r1, r2 float64) float64 { return r2 / r1 * (v2 - v1) }

func main() {
	fmt.Printf("inverting, 100k over 10k: gain %.1f, 0.25 V in gives %.2f V, input impedance 10k\n",
		inverting(1.0, 100e3, 10e3), inverting(0.25, 100e3, 10e3))
	fmt.Printf("non-inverting, 90k over 10k: gain %.1f; the follower: gain %.1f\n", noninverting(1.0, 90e3, 10e3),
		noninverting(1.0, 0.0, 10e3))
	// A 4-bit DAC: bit 3 through R, bit 2 through 2R, bit 1 through 4R, bit 0 through 8R, summed into R_f.
	r, rf, high := 10e3, 5e3, 3.3
	for _, code := range []int{0, 1, 2, 3, 8, 15} {
		total := 0.0
		for bit := 0; bit < 4; bit++ {
			if (code>>bit)&1 == 1 {
				total += high / (r * float64(int(1)<<(3-bit)))
			}
		}
		fmt.Printf("DAC code %2d (%04b): %7.4f V\n", code, code, tidy(-rf*total))
	}
	for _, amps := range []float64{0.5, 1.0, 2.0} {
		v2 := amps * 0.1 // across a 0.1 ohm shunt to ground
		fmt.Printf("%.1f A through 0.1 ohm, gain 100k / 10k: %.3f V\n", amps, difference(0.0, v2, 10e3, 100e3))
	}
	fmt.Printf("the same shunt on a 12 V rail, inputs 12.000 and 12.100 V: %.3f V\n", difference(12.0, 12.1, 10e3, 100e3))
}
