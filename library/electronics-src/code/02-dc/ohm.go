// Ohm's law, the power a resistor turns into heat, and the resistance of a conductor.
package main

import (
	"fmt"
	"math"
)

// rhoCopper is the resistivity of copper, ohm metres.
var rhoCopper = 1.68e-8

// ohm gives the current, conductance and power for a voltage across a resistance.
func ohm(volts, ohms float64) (amps, siemens, watts float64) {
	amps = volts / ohms
	return amps, 1 / ohms, volts * amps
}

// conductor is R = rho L / A.
func conductor(rho, length, area float64) float64 { return rho * length / area }

func main() {
	for _, c := range [][3]float64{{5.0, 220.0, 0.25}, {3.3, 1000.0, 0.125}, {12.0, 4.7, 0.25}} {
		volts, ohms, rating := c[0], c[1], c[2]
		amps, siemens, watts := ohm(volts, ohms)
		verdict := "too much"
		if watts < rating {
			verdict = "fine"
		}
		fmt.Printf("%.1f V across %.1f ohm: %.2f mA, G %.3f mS, %.1f mW, %s for a %.3f W part\n",
			volts, ohms, amps*1e3, siemens*1e3, watts*1e3, verdict, rating)
	}
	amps, ohms := 0.5, 10.0
	volts := amps * ohms
	fmt.Printf("%.1f A in %.0f ohm: V I %.3f W, I^2 R %.3f W, V^2 / R %.3f W\n", amps, ohms, volts*amps,
		amps*amps*ohms, volts*volts/ohms)
	radius := 0.1e-3
	wires := []struct {
		name         string
		length, area float64
	}{
		{"1 m of 0.5 mm^2 wire", 1.0, 0.5e-6},
		{"1 m of 0.2 mm diameter wire", 1.0, math.Pi * radius * radius},
		{"10 cm trace, 0.25 mm wide and 35 um thick", 0.1, 0.25e-3 * 35e-6},
	}
	for _, w := range wires {
		fmt.Printf("%s: %.1f mohm\n", w.name, conductor(rhoCopper, w.length, w.area)*1e3)
	}
}
