// An input series resistor: the least that keeps the clamp diode's current within 1 mA, the
// standard value above it, the power it takes, and the filter it makes with the pin.
package main

import (
	"fmt"
	"math"
)

var e12 = []int{10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82}

// e12Up is the smallest E12 value, from 10 ohms up, that is at least ohms.
func e12Up(ohms float64) int {
	for decade := 1; ; decade *= 10 {
		for _, e := range e12 {
			if float64(e*decade) >= ohms {
				return e * decade
			}
		}
	}
}

func main() {
	pi, clamp := math.Pi, 0.001 // A the clamp diode may carry
	inputs := []int{12, 24, 12, 48}
	supplies := []float64{3.3, 3.3, 5.0, 5.0}
	for k := range inputs {
		vin, vdd := inputs[k], supplies[k]
		least := (float64(vin) - vdd - 0.3) / clamp
		fit := e12Up(least)
		current := (float64(vin) - vdd - 0.3) / float64(fit)
		fmt.Printf("%2d V into a %.1f V pin: at least %5.0f ohms, fit %5d: %.2f mA, %5.2f mW; with 10 pF of pin, a cutoff of %.2f MHz\n",
			vin, vdd, least, fit, current*1000, current*current*float64(fit)*1000, 1/(2*pi*float64(fit)*10e-12)/1e6)
	}
}
