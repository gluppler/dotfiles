// Track width for a current by IPC-2221, I = k dT^0.44 A^0.725: the equation turned round for
// the cross-section, divided by the copper thickness; then the current each common width carries.
package main

import (
	"fmt"
	"math"
)

// width is the mm of track for current amps at a rise of rise degrees.
func width(current, rise, k, ounces float64) float64 {
	one := 1.0
	area := math.Pow(current/(k*math.Pow(rise, 0.44)), one/0.725) // square mils
	return area / (1.378 * ounces) * 0.0254                       // 1 oz copper is 1.378 mil thick
}

func carries(mm, rise, k, ounces float64) float64 {
	area := mm / 0.0254 * 1.378 * ounces
	return k * math.Pow(rise, 0.44) * math.Pow(area, 0.725)
}

func main() {
	fmt.Println("current  outer 10 C  outer 20 C  inner 10 C  outer 10 C, 2 oz")
	for _, i := range []float64{0.25, 0.5, 1.0, 2.0, 3.0, 5.0} {
		fmt.Printf("%5.2f A  %7.2f mm  %7.2f mm  %7.2f mm  %9.2f mm\n", i, width(i, 10, 0.048, 1), width(i, 20, 0.048, 1),
			width(i, 10, 0.024, 1), width(i, 10, 0.048, 2))
	}
	for _, mm := range []float64{0.15, 0.25, 0.5, 1.0, 2.0} {
		fmt.Printf("a %.2f mm outer track carries %.2f A for 10 C, %.2f A for 20 C\n", mm, carries(mm, 10, 0.048, 1),
			carries(mm, 20, 0.048, 1))
	}
	fmt.Printf("doubling the width multiplies the current by 2^0.725 = %.3f, not 2: a wide track cools less well for its size\n",
		math.Pow(2, 0.725))
}
