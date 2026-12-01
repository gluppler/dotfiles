// A current-sense resistor: R = V_full / I_full, and the power it takes, I^2 R. The solder and copper
// at each end add resistance that only a four-terminal (Kelvin) connection leaves out; the element's
// tempco and the thermocouple voltage where it meets the copper set the rest of the error.
package main

import "fmt"

func main() {
	full, drop := 10.0, 0.05 // A at full scale, and the drop wanted then, V
	r := drop / full
	p := full * full * r
	fmt.Printf("%.0f mV at %.0f A: R = %.1f mohm, taking %.2f W at full scale, %.0f%% of a 2 W part\n", drop*1e3, full,
		r*1e3, p, p/2*100)
	pad := 0.25e-3 // ohm of solder and copper at each end, inside the current path
	two := r + 2*pad
	fmt.Printf("measured at the current pads: %.2f mohm, %.1f%% high; at separate sense pads: %.2f mohm\n", two*1e3,
		(two-r)/r*100, r*1e3)
	names := []string{"manganin element, 50 ppm/C", "copper track, 3930 ppm/C"}
	ppms := []float64{50, 3930}
	for _, rise := range []int{10, 40} {
		for j, name := range names {
			fmt.Printf("%d C warmer, %s: reads %.2f%% high\n", rise, name, ppms[j]*1e-6*float64(rise)*100)
		}
	}
	emf := 1e-6 * 3 // manganin against copper: about 1 uV per C, with the ends 3 C apart
	for _, amps := range []float64{10.0, 1.0, 0.1, 0.01} {
		v := amps * r
		fmt.Printf("%6.2f A: %8.1f uV across it, and 3 uV of thermocouple voltage is %.3f%% of that\n", amps, v*1e6,
			emf/v*100)
	}
}
