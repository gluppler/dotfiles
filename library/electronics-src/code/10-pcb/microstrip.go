// Controlled impedance: microstrip impedance by IPC-2141, the width for 50 ohms, the effective
// permittivity, how fast a signal travels, and how long a track can be before it must be
// treated as a transmission line.
package main

import (
	"fmt"
	"math"
)

// Variables, not constants: Go would work constant expressions out exactly, not as the other languages do.
var er, t = 4.3, 0.035 // FR-4 and 1 oz copper, mm

func impedance(w, h float64) float64 {
	return 87 / math.Sqrt(er+1.41) * math.Log(5.98*h/(0.8*w+t))
}

func widthFor(ohms, h float64) float64 {
	return (5.98*h*math.Exp(-ohms*math.Sqrt(er+1.41)/87) - t) / 0.8
}

func effective(w, h float64) float64 {
	return (er+1)/2 + (er-1)/2/math.Sqrt(1+12*h/w)
}

func main() {
	h := 0.2 // mm of prepreg to the plane below
	for _, w := range []float64{0.1, 0.2, 0.3, 0.38} {
		fmt.Printf("w %.2f mm over h %.1f mm, w/h %.2f: Z0 = %6.2f ohm\n", w, h, w/h, impedance(w, h))
	}
	w50 := widthFor(50, h)
	fmt.Printf("50 ohm needs %.4f mm; back through the formula: %.4f ohm\n", w50, impedance(w50, h))
	fmt.Printf("on a 1.6 mm two-layer board it needs %.3f mm\n", widthFor(50, 1.6))
	e := effective(w50, h)
	c := 299.792458
	speed := c / math.Sqrt(e) // mm per ns
	inner := c / math.Sqrt(er)
	fmt.Printf("effective permittivity %.4f: %.1f mm/ns on the surface, %.1f mm/ns inside the board\n", e, speed, inner)
	fmt.Printf("100 mm of the 50 ohm track delays a signal %.4f ns\n", 100/speed)
	for _, rise := range []float64{5.0, 1.0, 0.5, 0.1} {
		fmt.Printf("rise time %3.1f ns: a transmission line beyond %6.1f mm, a sixth of the rise time\n", rise, speed*rise/6)
	}
}
