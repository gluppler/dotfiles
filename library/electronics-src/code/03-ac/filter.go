// RC low-pass and high-pass filters swept through the corner frequency, and decibels.
package main

import (
	"fmt"
	"math"
)

func main() {
	r, c := 1.6e3, 100e-9
	fc := 1 / (2 * math.Pi * r * c)
	fmt.Printf("1.6k and 100 nF: f_c = %.1f Hz\n", fc)
	for _, f := range []float64{10.0, 100.0, fc, 10e3, 100e3} {
		x := 2 * math.Pi * f * r * c // omega R C, which is f / f_c
		low := 1 / math.Sqrt(1+x*x)
		high := x / math.Sqrt(1+x*x)
		angle := math.Atan(x) * 180 / math.Pi
		fmt.Printf("  %8.1f Hz: low-pass %8.3f dB at %6.1f deg, high-pass %8.3f dB at %5.1f deg\n", f,
			20*math.Log10(low), -angle, 20*math.Log10(high), 90-angle)
	}
	for _, ratio := range []float64{2.0, 10.0, 0.5, 0.1, 1 / math.Sqrt(2)} {
		fmt.Printf("ratio %.3f: %7.2f dB as voltages, %7.2f dB as powers\n", ratio, 20*math.Log10(ratio),
			10*math.Log10(ratio))
	}
}
