// How long an electrolytic capacitor lasts. A wet aluminium part's life doubles for every 10 C
// cooler its core runs than its rating, L = L0 2^((T0 - T) / 10); a polymer part's grows tenfold for
// every 20 C. Ripple current heats the core by I^2 ESR times the can's thermal resistance. Leakage
// after a few minutes is specified as about 0.01 C V microamps, or 3 uA if that is more.
package main

import (
	"fmt"
	"math"
)

func main() {
	L0, T0 := 2000.0, 105.0 // rated life in hours at the rated temperature, C
	year := 8766.0          // hours
	fmt.Println("2000 h at 105 C, wet aluminium against polymer:")
	for _, t := range []float64{105.0, 85.0, 65.0, 45.0} {
		wet := L0 * math.Pow(2, (T0-t)/10)
		polymer := L0 * math.Pow(10, (T0-t)/20)
		fmt.Printf("  core at %5.1f C: wet %9.0f h (%5.1f years), polymer %10.0f h (%6.1f years)\n", t, wet, wet/year,
			polymer, polymer/year)
	}
	esr, theta, ambient := 0.1, 40.0, 65.0 // ohm, C per W from core to air, C
	for _, amps := range []float64{0.5, 1.0, 1.5} {
		rise := amps * amps * esr * theta
		life := L0 * math.Pow(2, (T0-ambient-rise)/10)
		fmt.Printf("%.1f A rms of ripple: core %5.2f C above %.0f C air, wet life %7.0f h (%.1f years)\n", amps, rise,
			ambient, life, life/year)
	}
	cs := []float64{470.0, 100.0, 10.0}
	vs := []float64{25.0, 16.0, 16.0}
	for i := range cs {
		leak := math.Max(0.01*cs[i]*vs[i], 3.0)
		fmt.Printf("%5.0f uF %2.0f V: leakage up to %6.1f uA after a few minutes at rated voltage\n", cs[i], vs[i], leak)
	}
}
