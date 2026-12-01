// Poles of first- and second-order systems, their step responses, and the same poles sampled.
package main

import (
	"fmt"
	"math"
)

func main() {
	pi, tau, gain := math.Pi, 0.5, 2.0
	fmt.Printf("first order, K = %.0f, tau = %.1f s: one pole, at s = %.1f\n", gain, tau, -1/tau)
	for _, t := range []float64{0.5, 1.0, 2.5} {
		fmt.Printf("  step response at %.1f s: %.4f\n", t, gain*(1-math.Exp(-t/tau)))
	}
	w0, period := 10.0, 0.01 // rad/s, and a 10 ms sampling period for z = e^(sT)
	for _, zeta := range []float64{0.2, 0.7, 1.0, 2.0, -0.1} {
		var words string
		var radius float64
		if zeta < 1 {
			re, im := -zeta*w0, w0*math.Sqrt(1-zeta*zeta)
			overshoot := math.Exp(-pi*zeta/math.Sqrt(1-zeta*zeta)) * 100
			words = fmt.Sprintf("s = %.3f +- %.3fj, overshoot %.1f%%", re, im, overshoot)
			radius = math.Exp(re * period)
		} else {
			root := w0 * math.Sqrt(zeta*zeta-1)
			a, b := -zeta*w0+root, -zeta*w0-root
			words = fmt.Sprintf("s = %.3f and %.3f, no overshoot", a, b)
			radius = math.Exp(a * period) // the slower pole is the larger z
		}
		verdict := "unstable"
		if radius < 1 {
			verdict = "stable"
		}
		fmt.Printf("zeta %4.1f: %s; |z| = %.4f, %s\n", zeta, words, radius, verdict)
	}
}
