// Thevenin and Norton equivalents, maximum power transfer, and a real source's sag.
package main

import "fmt"

func parallel(a, b float64) float64 { return a * b / (a + b) }

func main() {
	vs, r1, r2 := 12.0, 6e3, 3e3 // a divider, seen from across the lower resistor
	vTh := vs * r2 / (r1 + r2)   // the open-circuit voltage
	rTh := parallel(r1, r2)      // with the source zeroed, the battery becomes a wire
	iN := vTh / rTh              // the short-circuit current: the Norton source
	fmt.Printf("12 V on 6k over 3k: V_th %.3f V, R_th %.0f ohm, I_N %.3f mA, V_oc / I_sc %.0f ohm\n", vTh, rTh,
		iN*1e3, vTh/iN)
	for _, rl := range []float64{500.0, 1e3, 2e3, 4e3, 8e3} {
		i := vTh / (rTh + rl)
		fmt.Printf("  load %.0f ohm: %.3f V, %.3f mA, %.3f mW, %.0f%% efficient\n", rl, i*rl, i*1e3, i*i*rl*1e3,
			rl/(rTh+rl)*100)
	}
	fmt.Printf("  the most power, at R_L = R_th: %.3f mW\n", vTh*vTh/(4*rTh)*1e3)
	cells := []struct {
		name             string
		vOc, rInt, amps float64
	}{{"AA cell", 1.55, 0.15, 1.0}, {"coin cell", 3.0, 15.0, 0.03}}
	for _, c := range cells {
		fmt.Printf("%s: %.2f V open, %.2f ohm inside; at %.0f mA it gives %.3f V\n", c.name, c.vOc, c.rInt,
			c.amps*1e3, c.vOc-c.amps*c.rInt)
	}
	vOc, v, amps := 1.55, 1.40, 1.0
	fmt.Printf("measured %.2f V open and %.2f V at %.1f A: R_int = %.3f ohm\n", vOc, v, amps, (vOc-v)/amps)
}
