// An inductor's voltage and energy, the RL current rise, and an ideal transformer.
package main

import (
	"fmt"
	"math"
)

func main() {
	l, di, dt := 10e-3, 0.1, 1e-6
	fmt.Printf("10 mH whose %.0f mA stops in %.0f us: v = L di/dt = %.0f V\n", di*1e3, dt*1e6, l*di/dt)
	v, r := 12.0, 10.0
	l = 100e-3
	tau := l / r
	fmt.Printf("12 V across 10 ohm and 100 mH: tau = %.0f ms, current heads for %.2f A\n", tau*1e3, v/r)
	for n := 1; n <= 5; n++ {
		t := float64(n) * tau
		i := v / r * (1 - math.Exp(-t/tau))
		fmt.Printf("  t = %d tau: %.4f A, storing %.2f mJ\n", n, i, 0.5*l*i*i*1e3)
	}
	for _, k := range [][3]float64{{230.0, 12.0, 4.0}, {120.0, 5.0, 1.0}} {
		vp, vs, load := k[0], k[1], k[2]
		n := vp / vs // turns ratio N_p / N_s
		iS := vs / load
		fmt.Printf("%.0f V to %.0f V: %.2f turns to 1; %.2f A out takes %.1f mA in; the %.0f ohm load looks like %.0f ohm\n",
			vp, vs, n, iS, iS/n*1e3, load, n*n*load)
	}
	n := 10.0
	fmt.Printf("an 8 ohm speaker through a %.0f:1 transformer looks like %.0f ohm\n", n, n*n*8)
}
