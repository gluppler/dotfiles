// A chip resistor at high frequency: R in series with its inductance L, with capacitance C across
// both, so Z = (R + j w L) / (1 - w^2 L C + j w R C). Low values turn inductive, high values
// capacitive, and a value near sqrt(L / C) stays flat the longest. Then a leaded 22 Mohm part with
// 0.5 pF across it.
package main

import (
	"fmt"
	"math"
)

var L, C = 0.5e-9, 0.05e-12 // about right for an 0603 part: 0.5 nH, and 0.05 pF across it
var pi = math.Pi

// Magnitude and phase in degrees of the impedance at frequency f.
func z(r, f float64) (float64, float64) {
	w := 2 * pi * f
	a, b := r, w*L
	c, d := 1-w*w*L*C, w*r*C
	mag := math.Sqrt(a*a+b*b) / math.Sqrt(c*c+d*d)
	return mag, (math.Atan2(b, a) - math.Atan2(d, c)) * 180 / pi
}

// No minus sign on a value that prints as 0.0.
func tidy(x float64) float64 {
	if math.Abs(x) < 0.05 {
		return 0.0
	}
	return x
}

func main() {
	rs := []float64{1.0, 10.0, 100.0, 1e3, 10e3, 1e6}
	fmt.Printf("sqrt(L / C) = %.1f ohm\n", math.Sqrt(L/C))
	fmt.Println("|Z| / R and phase in degrees at 1 MHz, 10 MHz, 100 MHz, 1 GHz and 3 GHz:")
	for _, r := range rs {
		fmt.Printf("%8.0f ohm", r)
		for _, f := range []float64{1e6, 1e7, 1e8, 1e9, 3e9} {
			mag, phase := z(r, f)
			fmt.Printf("  %6.3f %6.1f", mag/r, tidy(phase))
		}
		fmt.Println()
	}
	for _, r := range rs {
		fL, fC := r/(2*pi*L), 1/(2*pi*r*C)
		if math.Abs(fL-fC) < 1e-9*fL {
			fmt.Printf("%8.0f ohm: both corners at %.1f MHz, and their first effects cancel\n", r, fL/1e6)
		} else if fL < fC {
			fmt.Printf("%8.0f ohm: turns inductive from R / (2 pi L) = %.1f MHz\n", r, fL/1e6)
		} else {
			fmt.Printf("%8.0f ohm: turns capacitive from 1 / (2 pi R C) = %.1f MHz\n", r, fC/1e6)
		}
	}
	r, c := 22e6, 0.5e-12
	fmt.Printf("22 Mohm with 0.5 pF across it: the capacitor's reactance falls to a tenth of R at %.1f kHz\n",
		10/(2*pi*r*c)/1e3)
}
