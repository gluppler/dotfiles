// A MOSFET's on-resistance rises with temperature, here by 0.6 % per C, so its loss heats it, which
// raises the loss: TJ = TA + thJA I^2 R25 (1 + a (TJ - 25)). Solved for TJ, this settles if
// thJA I^2 R25 a < 1 and runs away otherwise. An inductive load switched off with nothing to clamp it
// drives the MOSFET into avalanche, which it survives only up to its rated energy:
// E = L I^2 / 2 x VBR / (VBR - VDD), more than the energy the inductor held.
package main

import "fmt"

func main() {
	ta, amps, a := 50.0, 10.0, 0.006
	fmt.Println("10 A held on in 50 C air:")
	names := []string{"4 mOhm, 40 C/W ", "10 mOhm, 40 C/W", "20 mOhm, 40 C/W", "25 mOhm, 70 C/W"}
	r25s := []float64{0.004, 0.010, 0.020, 0.025}
	jas := []float64{40.0, 40.0, 40.0, 70.0}
	for i := range names {
		k := jas[i] * amps * amps * r25s[i]
		den := 1 - k*a
		if den <= 0 {
			fmt.Printf("  %s: runs away; every degree adds more than a degree\n", names[i])
			continue
		}
		tj := (ta + k*(1-25*a)) / den
		r := r25s[i] * (1 + a*(tj-25))
		note := ""
		if tj > 150 {
			note = ", over the 150 C limit"
		}
		fmt.Printf("  %s: junction %6.1f C, R %5.2f mOhm, %5.2f W%s\n", names[i], tj, r*1000, amps*amps*r, note)
	}
	ell, i, vbr, vdd := 1e-3, 5.0, 60.0, 24.0
	stored := ell * i * i / 2
	fmt.Printf("1 mH carrying 5 A, switched off from 24 V with no clamp, VBR 60 V: the inductor held %.1f mJ, the "+
		"MOSFET takes %.1f mJ\n", stored*1000, stored*vbr/(vbr-vdd)*1000)
}
