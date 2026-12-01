// Real capacitors: impedance against frequency with ESR and ESL, the self-resonant frequency,
// and the load capacitors a crystal needs.
package main

import (
	"fmt"
	"math"
)

var e12 = []int{10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82} // tenths of a pF, and ten times those

func main() {
	pi := math.Pi
	type part struct {
		name        string
		c, esl, esr float64
	}
	for _, p := range []part{{"100 nF", 100e-9, 1e-9, 0.02}, {"10 uF", 10e-6, 2e-9, 0.005}} {
		f0 := 1 / (2 * pi * math.Sqrt(p.esl*p.c))
		fmt.Printf("%s: ESL %.0f nH, ESR %.0f mohm, self-resonant at %.3f MHz\n", p.name, p.esl*1e9, p.esr*1000, f0/1e6)
		for _, f := range []float64{1e5, 1e6, f0, 1e8, 1e9} {
			w := 2 * pi * f
			x := w*p.esl - 1/(w*p.c) // the reactance: negative is a capacitor, positive an inductor
			z := math.Sqrt(p.esr*p.esr + x*x)
			words := "now an inductor"
			if math.Abs(x) < 1e-9 {
				words = "only the ESR left"
			} else if x < 0 {
				words = "still a capacitor"
			}
			fmt.Printf("  %9.3f MHz: |Z| = %9.4f ohm, %s\n", f/1e6, z, words)
		}
	}
	for _, crystal := range [][2]float64{{12.5, 4.0}, {8.0, 4.0}, {6.0, 3.0}, {18.0, 4.0}} {
		cl, stray := crystal[0], crystal[1]
		want := 2 * (cl - stray)
		best := 0
		for _, decade := range []int{1, 10} {
			for _, e := range e12 {
				if best == 0 || math.Abs(float64(e*decade)-want*10) < math.Abs(float64(best)-want*10) {
					best = e * decade
				}
			}
		}
		fmt.Printf("crystal C_L %4.1f pF, %.0f pF stray: C1 = C2 = 2 (C_L - C_stray) = %4.1f pF, fit %4.1f pF, giving %5.2f pF\n",
			cl, stray, want, float64(best)/10, float64(best)/10/2+stray)
	}
}
