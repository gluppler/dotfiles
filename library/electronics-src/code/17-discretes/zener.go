// A Zener diode as a shunt regulator, and a TVS diode as a clamp. The series resistor must pass the
// largest load current plus a little for the Zener at the lowest input: R <= (Vin,min - VZ) / (IL + IZ).
// With no load at the highest input all of it goes through the Zener. Its dynamic resistance rz sets how
// well it regulates. A TVS diode clamps at about VBR + Rd I, where Rd comes from the datasheet's
// breakdown and clamping voltages; a surge from a source resistance Rs drives I = (V - VBR) / (Rs + Rd).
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
	vmin, vmax, vz, iload, izmin, rz := 9.0, 15.0, 5.6, 0.020, 0.005, 10.0
	rmax := (vmin - vz) / (iload + izmin)
	r := below(rmax)
	fmt.Printf("5.6 V from 9 to 15 V, up to 20 mA: R at most %.1f ohm, use %.0f ohm\n", rmax, r)
	fmt.Printf("no load at 15 V: Zener %.3f W, resistor %.3f W\n", vz*(vmax-vz)/r, (vmax-vz)*(vmax-vz)/r)
	fmt.Printf("line regulation, 9 to 15 V with no load: %.0f mV\n", (vmax-vmin)*rz/(r+rz)*1000)
	fmt.Printf("load regulation, 0 to 20 mA: %.0f mV\n", iload*rz*r/(r+rz)*1000)
	vwm, vbr, vc, ipp := 28.0, 31.1, 45.4, 13.2 // a 600 W TVS for a 24 V line, rated for 10/1000 us pulses
	rd := (vc - vbr) / ipp
	fmt.Printf("TVS for a 24 V line: stand-off %.0f V, breakdown %.1f V, %.1f V at %.1f A: Rd %.3f ohm\n", vwm, vbr, vc,
		ipp, rd)
	surges := []float64{500.0, 1000.0, 500.0}
	rss := []float64{42.0, 42.0, 2.0}
	for k := range surges {
		i := (surges[k] - vbr) / (rss[k] + rd)
		fmt.Printf("  %4.0f V through %2.0f ohm: %6.1f A, clamped at %6.1f V, %7.0f W peak\n", surges[k], rss[k], i,
			vbr+rd*i, (vbr+rd*i)*i)
	}
}
