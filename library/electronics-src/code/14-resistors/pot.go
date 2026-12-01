// Potentiometers. A linear pot loaded by R_L gives x / (1 + x (1 - x) R_pot / R_L) of its input
// instead of x. An audio (A) taper follows r(x) = (81^x - 1) / 80, a tenth at half travel. A digital
// pot is a counter driving switches along a string of resistors: here an 8-bit one with an up/down
// interface, starting at mid-scale and stopping at its ends, 10 kohm end to end, 75 ohm of wiper.
package main

import (
	"fmt"
	"math"
)

func main() {
	rp := 10e3
	for _, rl := range []float64{10e3, 100e3} {
		fmt.Printf("10 kohm linear pot into %.0f kohm:\n", rl/1e3)
		for _, x := range []float64{0.25, 0.5, 0.75} {
			out := x / (1 + x*(1-x)*rp/rl)
			fmt.Printf("  at %.2f of its travel: %.4f of the input instead of %.4f, %.1f%%\n", x, out, x, (out-x)/x*100)
		}
	}
	fmt.Println("audio taper, r(x) = (81^x - 1) / 80:")
	for k := 0; k < 5; k++ {
		x := float64(k) / 4
		r := (math.Pow(81, x) - 1) / 80
		if r == 0 {
			fmt.Printf("  at %.2f of its travel: 0, off\n", x)
		} else {
			fmt.Printf("  at %.2f of its travel: %.4f of the input, %.2f dB\n", x, r, 20*math.Log10(r))
		}
	}
	ends, wiper := 10e3, 75.0
	steps := 256
	code := steps / 2
	fmt.Printf("digital pot, %d steps: from reset the code is %d\n", steps, code)
	ups := []bool{false, true, true, false, true}
	counts := []int{74, 10, 250, 300, 128}
	for i, up := range ups {
		for n := 0; n < counts[i]; n++ {
			if up && code < steps-1 {
				code++
			} else if !up && code > 0 {
				code--
			}
		}
		word := "down"
		if up {
			word = "up"
		}
		fmt.Printf("  %-4s %3d pulses: code %3d, wiper to B %8.1f ohm, wiper to A %8.1f ohm\n", word, counts[i], code,
			float64(code)/float64(steps)*ends+wiper, float64(steps-code)/float64(steps)*ends+wiper)
	}
}
