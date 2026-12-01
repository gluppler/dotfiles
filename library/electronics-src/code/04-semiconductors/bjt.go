// A bipolar transistor's currents, a saturated switch, and the gain of a common-emitter stage.
package main

import "fmt"

// vt is the thermal voltage near 27 C.
var vt = 0.02585

func main() {
	beta, iB := 150.0, 20e-6
	iC := beta * iB
	fmt.Printf("beta %.0f and I_B %.0f uA: I_C %.2f mA, I_E %.2f mA, I_C / I_E %.4f\n", beta, iB*1e6, iC*1e3,
		(iC+iB)*1e3, iC/(iC+iB))

	// The page's switch: a 3.3 V pin through 1k drives the base; the collector feeds a red LED from 5 V.
	vIn, rB, rC := 3.3, 1e3, 150.0
	iB = (vIn - 0.7) / rB
	supply, led, sat := 5.0, 2.0, 0.1 // LED 2 V, saturated transistor 0.1 V
	iC = (supply - led - sat) / rC
	fmt.Printf("switch: I_B %.2f mA, I_C %.2f mA, forced gain %.1f; at beta 100 it needs only %.3f mA\n", iB*1e3,
		iC*1e3, iC/iB, iC/100*1e3)
	fmt.Printf("  for a forced gain of 10, R_B at most %.0f ohm\n", (vIn-0.7)/(iC/10))

	for _, iC := range []float64{0.1e-3, 1e-3, 5e-3} {
		gm := iC / vt
		rC := 2.5 / iC // drops half of a 5 V supply at the operating point
		fmt.Printf("I_C %.1f mA: g_m %7.2f mS, R_C %6.0f ohm, A_v %.1f\n", iC*1e3, gm*1e3, rC, -gm*rC)
	}
	fmt.Println("  the gain is the voltage across R_C over V_T, whatever the current")
}
