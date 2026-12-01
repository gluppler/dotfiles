// Euler's formula summed from its series, and the impedance of R, L and C in series.
package main

import (
	"fmt"
	"math"
)

// euler sums e^(j theta) as 1 + j theta + (j theta)^2 / 2! + ...; each term is the last times j theta / k.
func euler(theta float64, terms int) (sumRe, sumIm float64) {
	re, im := 1.0, 0.0
	sumRe, sumIm = 1.0, 0.0
	for k := 1; k < terms; k++ {
		re, im = -im*theta/float64(k), re*theta/float64(k)
		sumRe += re
		sumIm += im
	}
	return
}

func main() {
	third := math.Pi
	third /= 3
	for _, theta := range []float64{third, 1.0, 2.5} {
		re, im := euler(theta, 20)
		fmt.Printf("theta %.4f: series %.6f + %.6fj, cos + j sin %.6f + %.6fj\n", theta, re, im, math.Cos(theta),
			math.Sin(theta))
	}
	r, l, c := 100.0, 10e-6, 100e-9
	fmt.Println("100 ohm, 10 uH and 100 nF in series:")
	for _, f := range []float64{1e3, 50e3, 500e3, 10e6} {
		w := 2 * math.Pi * f
		xL, xC := w*l, 1/(w*c)
		x := xL - xC // Z = R + j (omega L - 1 / (omega C))
		fmt.Printf("  %8.0f kHz: X_L %9.2f, X_C %9.2f, |Z| %9.2f ohm at %6.1f deg\n", f/1e3, xL, xC, math.Hypot(r, x),
			math.Atan2(x, r)*180/math.Pi)
	}
}
