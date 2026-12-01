// Choosing a buck converter's inductor. The inductor current rises while the switch joins it to the
// input and falls while it joins it to ground, by dI = (Vin - Vout) D / (L f) each cycle, where
// D = Vout / Vin. A ripple of 20 to 40 % of the load current is usual. The peak, I + dI / 2, must stay
// below the saturation current, and the rms, sqrt(I^2 + dI^2 / 12), heats the winding resistance.
// The last part steps the inductor current one clock at a time, in whole units, as hardware would.
package main

import (
	"fmt"
	"math"
)

func main() {
	vin, iout, f, dcr := 12.0, 3.0, 500e3, 0.020                    // V, A, Hz, ohm
	e6 := []float64{1.0, 1.5, 2.2, 3.3, 4.7, 6.8, 10.0, 15.0, 22.0} // uH
	fmt.Println("12 V in, 3 A out, 500 kHz, aiming for 30 % ripple:")
	for _, vout := range []float64{5.0, 3.3, 1.2} {
		d := vout / vin
		want := (vin - vout) * d / (f * 0.3 * iout)
		ell := 0.0
		for _, value := range e6 {
			if value*1e-6 >= want {
				ell = value * 1e-6
				break
			}
		}
		ripple := (vin - vout) * d / (ell * f)
		rms := math.Sqrt(iout*iout + ripple*ripple/12)
		fmt.Printf("  %.1f V: D %.3f, L >= %.2f uH, use %.1f uH: ripple %.3f A, peak %.3f A, rms %.3f A, %.0f mW in 20 mOhm\n",
			vout, d, want*1e6, ell*1e6, ripple, iout+ripple/2, rms, rms*rms*dcr*1000)
	}
	// 200 clocks of 10 ns a cycle; the switch is on for 55 of them, D = 0.275 = 3.3 / 12. With 4.7 uH the
	// current climbs (12 - 3.3) V x 10 ns / 4.7 uH a clock while on and falls 3.3 V x 10 ns / 4.7 uH while
	// off: 145 and 55 units of the same size, so a cycle ends where it began.
	unit := (12.0 - 3.3) * 10e-9 / 4.7e-6 / 145
	count, units, low, high := 0, 0, 0, 0
	ends := []int{}
	for step := 0; step < 600; step++ {
		if count < 55 {
			units += 145
		} else {
			units -= 55
		}
		if count == 199 {
			count = 0
		} else {
			count++
		}
		low, high = min(low, units), max(high, units)
		if count == 0 {
			ends = append(ends, units)
		}
	}
	fmt.Println("stepped model, 200 clocks a cycle, on for 55: +145 units a clock on, -55 off")
	fmt.Printf("  at the end of each cycle: %d %d %d units, so no drift\n", ends[0], ends[1], ends[2])
	swing := float64(high-low) * unit
	fmt.Printf("  swing %d units of %.4f mA = %.3f A, from %.3f to %.3f A about 3 A\n", high-low, unit*1000, swing,
		iout-swing/2, iout+swing/2)
}
