// An integrator fed a square wave, stepped through time, and a differentiator that undoes it.
package main

import (
	"fmt"
	"math"
)

// tidy shows a rounding remainder such as -4e-15, where the answer is zero, as zero.
func tidy(x float64) float64 {
	if math.Abs(x) < 1e-9 {
		return 0
	}
	return x
}

func main() {
	r, c, dt := 10e3, 100e-9, 10e-6
	rc := r * c
	out := 0.0
	fmt.Printf("RC %.0f ms; input +1 V for 2 ms, then -1 V for 2 ms; steps of %.0f us\n", rc*1e3, dt*1e6)
	for k := 1; k <= 400; k++ {
		vIn := 1.0
		if k > 200 {
			vIn = -1.0
		}
		before := out
		out -= vIn * dt / rc // v_out = -(1/RC) * the integral of v_in
		if k%50 == 0 {
			back := -rc * (out - before) / dt // the differentiator: v = -RC dv_in/dt
			fmt.Printf("  %.1f ms: in %2.0f V, integrator %7.4f V, differentiator of that %7.4f V\n",
				float64(k)*dt*1e3, vIn, tidy(out), back)
		}
	}
}
