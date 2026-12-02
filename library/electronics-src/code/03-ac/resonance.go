// The resonant frequency, damping ratio and quality factor of a series RLC circuit.
package main

import (
	"fmt"
	"math"
)

func main() {
	l, c := 10e-6, 100e-9
	w0 := 1 / math.Sqrt(l*c)
	f0 := w0 / (2 * math.Pi)
	fmt.Printf("10 uH and 100 nF: omega_0 %.0f rad/s, f_0 %.3f kHz, sqrt(L/C) %.2f ohm\n", w0, f0/1e3, math.Sqrt(l/c))
	for _, r := range []float64{1.0, 5.0, 20.0, 50.0} {
		zeta := r / 2 * math.Sqrt(c/l)
		q := 1 / (2 * zeta)
		kind := "overdamped"
		if math.Abs(zeta-1) < 1e-9 {
			kind = "critically damped"
		} else if zeta < 1 {
			kind = fmt.Sprintf("rings at %.3f kHz", f0*math.Sqrt(1-zeta*zeta)/1e3)
		}
		fmt.Printf("  R %4.0f ohm: zeta %.3f, Q %6.2f, bandwidth %7.3f kHz, %s\n", r, zeta, q, f0/q/1e3, kind)
	}
}
