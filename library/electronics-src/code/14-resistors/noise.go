// Thermal noise, v = sqrt(4 k T R B), the same for every resistor of one value whatever it is made
// of; and current noise, which flows only while a direct voltage is across the part and is rated as a
// noise index in dB: microvolts of noise per volt of DC, in each decade of frequency.
package main

import (
	"fmt"
	"math"
)

func main() {
	k, T := 1.380649e-23, 300.0 // Boltzmann's constant, J/K; and room temperature, K
	fmt.Println("thermal noise at 300 K, as a voltage in series or a current in parallel:")
	for _, r := range []float64{50.0, 1e3, 10e3, 100e3, 1e6} {
		density := math.Sqrt(4 * k * T * r)
		fmt.Printf("  %9.0f ohm: %7.3f nV/rtHz, %7.3f pA/rtHz, %7.3f uV rms over 20 kHz\n", r, density*1e9,
			math.Sqrt(4*k*T/r)*1e12, density*math.Sqrt(20e3)*1e6)
	}
	volts, r, f1, f2 := 10.0, 100e3, 10.0, 10e3
	decades := math.Log10(f2 / f1)
	thermal := math.Sqrt(4 * k * T * r * (f2 - f1))
	fmt.Printf("100 kohm with %.0f V across it, %.0f Hz to %.0f Hz, %.0f decades: thermal noise %.3f uV rms\n", volts,
		f1, f2, decades, thermal*1e6)
	kinds := []string{"thick film", "thin film", "metal foil"}
	indices := []float64{-10.0, -30.0, -40.0}
	for i, kind := range kinds {
		per := math.Pow(10, indices[i]/20) // uV of noise per V of DC, per decade
		excess := per * 1e-6 * volts * math.Sqrt(decades)
		total := math.Sqrt(thermal*thermal + excess*excess)
		fmt.Printf("  %-10s, index %.0f dB = %.4f uV/V: current noise %.3f uV, total %.3f uV rms\n", kind, indices[i],
			per, excess*1e6, total*1e6)
	}
}
