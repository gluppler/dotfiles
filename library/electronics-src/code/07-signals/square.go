// A square wave rebuilt from its odd harmonics, and how a fast clock's harmonics fall off.
package main

import (
	"fmt"
	"math"
)

var pi = math.Pi

// partial is 4/pi times the sum of sin(k w t) / k over the first `terms` odd k; t in periods.
func partial(t float64, terms int) float64 {
	total := 0.0
	for n := 0; n < terms; n++ {
		k := float64(2*n + 1)
		total += math.Sin(2*pi*k*t) / k
	}
	return 4 / pi * total
}

func main() {
	for _, terms := range []int{1, 3, 10, 50} {
		peak := 0.0
		for s := 1; s < 500; s++ { // the high half of the period
			peak = math.Max(peak, partial(float64(s)/1000, terms))
		}
		fmt.Printf("%2d odd harmonics: %.4f mid-way along the high half, peak %.4f\n", terms, partial(0.25, terms), peak)
	}
	fmt.Println("the peak settles near 1.18, not 1: the Gibbs overshoot never goes away")
	for _, k := range []int{1, 3, 5, 7, 9, 21, 99} {
		fmt.Printf("a 10 MHz clock's harmonic %2d, at %4d MHz: %6.1f dB\n", k, 10*k, 20*math.Log10(1/float64(k)))
	}
}
