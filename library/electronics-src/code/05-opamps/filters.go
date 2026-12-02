// An inverting low-pass filter with gain, and Sallen-Key second-order low-pass filters.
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

func main() {
	rin, rf, cf := 10e3, 100e3, 1.6e-9
	fc := 1 / (2 * math.Pi * rf * cf)
	fmt.Printf("inverting low-pass, 100k over 10k with 1.6 nF: gain %.0f, f_c %.1f Hz\n", rf/rin, fc)
	for _, ratio := range []float64{0.1, 1.0, 10.0} {
		mag := rf / rin / math.Sqrt(1+ratio*ratio)
		fmt.Printf("  %7.1f Hz: gain %6.3f, %6.2f dB\n", ratio*fc, mag, 20*math.Log10(mag))
	}
	r1, r2 := 10e3, 10e3
	for _, c := range [][2]float64{{10e-9, 10e-9}, {20e-9, 10e-9}, {40e-9, 10e-9}} {
		c1, c2 := c[0], c[1]
		root := math.Sqrt(r1 * r2 * c1 * c2)
		fc := 1 / (2 * math.Pi * root)
		q := root / (c2 * (r1 + r2))
		fmt.Printf("Sallen-Key, 10k and 10k, C1 %.0f nF, C2 %.0f nF: f_c %.1f Hz, Q %.3f\n", c1*1e9, c2*1e9, fc, q)
		for _, ratio := range []float64{0.5, 1.0, 2.0, 10.0} {
			re, im := 1-ratio*ratio, ratio/q // H = 1 / (1 - x^2 + j x / Q), x = f / f_c
			fmt.Printf("    at %4.1f f_c: %7.2f dB\n", ratio, tidy(-10*math.Log10(re*re+im*im)))
		}
	}
}
