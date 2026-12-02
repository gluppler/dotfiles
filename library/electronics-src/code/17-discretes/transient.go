// Short pulses. The die and its package store heat, so a pulse too short to warm them through raises
// the junction far less than the same power held steady. Datasheets plot this as a transient thermal
// impedance and often give it as resistances and time constants: Z(t) = sum Ri (1 - exp(-t / taui)).
// A single pulse of power P lasting t raises the junction by P Z(t). For a train of such pulses at duty
// cycle D, a common approximation is Z = D thJC + (1 - D) Z(t).
package main

import (
	"fmt"
	"math"
)

var rs = []float64{0.15, 0.35, 0.50}   // C/W
var taus = []float64{1e-4, 3e-3, 5e-2} // s: a part in TO-220 with thJC = 1.0 C/W

func z(t float64) float64 {
	total := 0.0
	for i := range rs {
		total += rs[i] * (1 - math.Exp(-t/taus[i]))
	}
	return total
}

func main() {
	fmt.Println("transient thermal impedance, 1.0 C/W held steady:")
	ts := []float64{1e-5, 1e-4, 1e-3, 1e-2, 1e-1, 1.0}
	for _, t := range ts {
		fmt.Printf("  %8.2f ms: %.4f C/W\n", t*1e3, z(t))
	}
	tc, tjmax := 75.0, 175.0
	fmt.Println("the largest single pulse with the case at 75 C:")
	for _, t := range ts[1:4] {
		fmt.Printf("  %6.2f ms: %7.1f W\n", t*1e3, (tjmax-tc)/z(t))
	}
	fmt.Printf("  held steady: %7.1f W\n", (tjmax-tc)/1.0)
	fmt.Println("100 W pulses of 1 ms, case at 75 C:")
	for _, d := range []float64{0.0, 0.1, 0.5} {
		zz := d*1.0 + (1-d)*z(1e-3)
		fmt.Printf("  duty %.1f: rise %5.1f C, junction %5.1f C\n", d, 100*zz, tc+100*zz)
	}
}
