// An LED's series resistor from a pin, rounded up to a standard value; and pull-up resistors:
// the smallest a pin can pull low, the rise time on a bus, and the current drawn while low.
package main

import "fmt"

var e12 = []int{10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82}

// e12Up is the smallest E12 value, from 10 ohms up, that is at least ohms.
func e12Up(ohms float64) int {
	for decade := 1; ; decade *= 10 {
		for _, e := range e12 {
			if float64(e*decade) >= ohms {
				return e * decade
			}
		}
	}
}

func main() {
	type led struct {
		supply float64
		colour string
		vf     float64
		ma     int
	}
	leds := []led{{3.3, "red", 2.0, 5}, {3.3, "yellow", 2.1, 5}, {5.0, "red", 2.0, 10}, {5.0, "white", 3.0, 5}, {3.3, "blue", 3.0, 1}}
	for _, l := range leds {
		r := (l.supply - l.vf) / (float64(l.ma) / 1000)
		fit := e12Up(r)
		current := (l.supply - l.vf) / float64(fit)
		fmt.Printf("%.1f V, %-6s LED at %.1f V, %2d mA: R = %5.0f ohms, fit %3d: %.2f mA, %.1f mW in the resistor\n",
			l.supply, l.colour, l.vf, l.ma, r, fit, current*1000, current*current*float64(fit)*1000)
	}
	vdd, vol, iol, c := 3.3, 0.4, 0.003, 50e-12 // a pin that sinks 3 mA at 0.4 V, and 50 pF of wiring
	fmt.Printf("pull-up on %.1f V: at least (V_DD - V_OL) / I_OL = %.0f ohms\n", vdd, (vdd-vol)/iol)
	for _, r := range []int{1000, 2200, 4700, 10000, 47000} {
		fmt.Printf("  %5d ohms: rise time 2.2 R C = %6.0f ns, %.3f mA while held low\n", r, 2.2*float64(r)*c*1e9,
			vdd/float64(r)*1000)
	}
}
