// Bipolar transistors as switches. To saturate, a transistor needs a base current well above IC / hFE:
// a forced gain IC / IB of 10 to 20 for an ordinary transistor, about 250 for a Darlington. A Darlington's
// gain is about the product of its two transistors' gains, b1 b2 + b1 + b2, but it cannot saturate below
// one VBE plus the first transistor's saturation voltage, so it runs hotter.
package main

import "fmt"

var e24 = []float64{1.0, 1.1, 1.2, 1.3, 1.5, 1.6, 1.8, 2.0, 2.2, 2.4, 2.7, 3.0, 3.3, 3.6, 3.9, 4.3, 4.7, 5.1, 5.6, 6.2,
	6.8, 7.5, 8.2, 9.1}

// below gives the largest E24 value not above x.
func below(x float64) float64 {
	d, best := 1.0, 0.0
	for d*10 <= x {
		d *= 10
	}
	for _, v := range e24 {
		if v*d <= x {
			best = v * d
		}
	}
	return best
}

func main() {
	vgpio, vbe := 3.3, 0.75
	coil := 12.0 / 400.0
	ib := coil / 10
	rb := below((vgpio - vbe) / ib)
	fmt.Printf("relay coil, 12 V and 400 ohm: %.0f mA; a forced gain of 10 wants %.1f mA of base current\n", coil*1000,
		ib*1000)
	fmt.Printf("  base resistor from 3.3 V: at most %.0f ohm, use %.0f: %.2f mA\n", (vgpio-vbe)/ib, rb,
		(vgpio-vbe)/rb*1000)
	amps := 2.0
	fmt.Println("a 2 A solenoid:")
	names := []string{"single transistor", "Darlington       "}
	gains := []float64{10.0, 250.0}
	vsats := []float64{0.5, 1.1}
	for i := range names {
		fmt.Printf("  %s: base current %5.1f mA, saturation %.1f V, %.1f W\n", names[i], amps/gains[i]*1000, vsats[i],
			vsats[i]*amps)
	}
	fmt.Printf("  25 mOhm MOSFET   : no gate current once switched, %.2f W\n", amps*amps*0.025)
	b1, b2 := 50.0, 30.0
	fmt.Printf("a Darlington of gains %.0f and %.0f: %.0f in all\n", b1, b2, b1*b2+b1+b2)
}
