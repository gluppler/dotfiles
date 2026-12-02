// Electrostatic discharge. A charged person is modelled as a capacitor discharging through a resistor: the
// human body model used to rate chips is 100 pF and 1.5 kohm; the IEC 61000-4-2 test that products must pass is
// 150 pF and 330 ohm, with a faster edge whose first peak the standard sets at 3.75 A per kV. A TVS diode across
// the line conducts above its breakdown voltage and holds the line near Vc = Vbr + I Rdyn, and a resistor between
// it and the chip limits the current into the pin's own small clamp diodes. The TVS's capacitance loads the signal:
// on a 50 ohm line it sees 25 ohm, source and load in parallel, and the edge rolls off at 1 / (2 pi 25 C).
package main

import (
	"fmt"
	"math"
)

func main() {
	fmt.Println("  kV   HBM peak A   HBM mJ   IEC V/R A   IEC first peak A   IEC mJ")
	for _, kv := range []int{2, 4, 8, 15} {
		v := float64(kv) * 1000.0
		fmt.Printf("%4d%13.3f%9.3f%12.2f%19.2f%9.3f\n", kv, v/1500, 0.5*100e-12*v*v*1000, v/330, 3.75*float64(kv),
			0.5*150e-12*v*v*1000)
	}
	vbr, rdyn := 6.0, 0.4
	fmt.Printf("a TVS breaking down at %.1f V with %.1f ohm, before a 3.3 V chip whose pin clamps at 3.9 V\n", vbr, rdyn)
	fmt.Println("  kV   current A   clamp V   pin mA through 22, 47, 100 and 220 ohm")
	for _, kv := range []int{2, 4, 8, 15} {
		i := 3.75 * float64(kv)
		vc := vbr + i*rdyn
		line := fmt.Sprintf("%4d%12.2f%10.2f", kv, i, vc)
		for _, r := range []int{22, 47, 100, 220} {
			line += fmt.Sprintf("%8.0f", (vc-3.9)/float64(r)*1000)
		}
		fmt.Println(line)
	}
	fmt.Println("  series ohm   corner with a 5 pF pin, MHz")
	for _, r := range []int{22, 47, 100, 220} {
		fmt.Printf("%12d%12.0f\n", r, 1/(2*math.Pi*float64(r)*5e-12)/1e6)
	}
	fmt.Println("  TVS pF   corner on a 50 ohm line, MHz")
	for _, c := range []float64{0.2, 0.5, 1.0, 5.0, 30.0} {
		fmt.Printf("%8.1f%10.0f\n", c, 1/(2*math.Pi*25*c*1e-12)/1e6)
	}
}
