// Kirchhoff's laws checked: the currents at a node, and the voltages round a loop.
package main

import (
	"fmt"
	"math"
)

// tidy shows a rounding remainder such as -4e-16, where the answer is zero, as zero.
func tidy(x float64) float64 {
	if math.Abs(x) < 1e-9 {
		return 0
	}
	return x
}

func main() {
	// Currents into one node, in milliamperes: positive flows in, negative flows out.
	node := []float64{3.0, -1.0, -2.0}
	total := 0.0
	for _, i := range node {
		total += i
	}
	fmt.Printf("node: %.1f mA in, %.1f mA and %.1f mA out, signed sum %.3f mA\n", node[0], -node[1], -node[2],
		tidy(total))

	// A 9 V battery driving 1k, 2k and 3k in series: one loop, one current.
	battery, resistors := 9.0, []float64{1000.0, 2000.0, 3000.0}
	totalR := 0.0
	for _, r := range resistors {
		totalR += r
	}
	current := battery / totalR
	fmt.Printf("loop: %.3f mA through %.0fk\n", current*1e3, totalR/1000)
	potential := battery
	fmt.Printf("  the battery lifts the walk to %.3f V\n", potential)
	for k, r := range resistors {
		drop := current * r
		potential -= drop
		fmt.Printf("  R%d, %.0fk, drops %.3f V, leaving %.3f V\n", k+1, r/1000, drop, tidy(potential))
	}
	fmt.Printf("  back at the start at %.3f V: the rises and drops sum to zero\n", tidy(potential))
}
