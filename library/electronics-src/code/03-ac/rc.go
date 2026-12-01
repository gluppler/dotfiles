// An RC circuit charging and discharging, step by time constant, and the time to reach a threshold.
package main

import (
	"fmt"
	"math"
)

func main() {
	r, c, v := 10e3, 100e-6, 5.0
	tau := r * c
	fmt.Printf("10k and 100 uF from %.0f V: tau = %.2f s, first current %.2f mA\n", v, tau, v/r*1e3)
	for n := 1; n <= 5; n++ {
		t := float64(n) * tau
		fall := math.Exp(-t / tau)
		up := v * (1 - fall)
		fmt.Printf("  t = %d tau: charged to %.3f V (%.1f%%), %.3f V left discharging (%.1f%%), current %.4f mA\n",
			n, up, up/v*100, v*fall, fall*100, v/r*fall*1e3)
	}
	for _, vth := range []float64{1.0, 2.5, 4.0} {
		// Solve v (1 - e^(-t/tau)) = vth for t.
		fmt.Printf("  reaches %.1f V after %.3f s\n", vth, -tau*math.Log(1-vth/v))
	}
}
