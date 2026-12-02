// An NTC thermistor in a divider read by a 12-bit ADC, as in the figure: resistance, voltage and
// code at each temperature, the temperature read back through the beta equation, and the
// resolution near room temperature.
package main

import (
	"fmt"
	"math"
)

// Variables, not constants: Go would work constant expressions out exactly, not as the other languages do.
var r0, t0, beta, vref = 10e3, 298.15, 3950.0, 3.3 // 10k at 25 C on top of the divider, 10k below

func resistance(celsius float64) float64 {
	return r0 * math.Exp(beta*(1/(celsius+273.15)-1/t0))
}

// temperature is 1/T = 1/T0 + ln(R/R0)/beta, from the middle of the ADC step.
func temperature(code int) float64 {
	v := (float64(code) + 0.5) * vref / 4096
	r := r0 * (vref - v) / v
	return 1/(1/t0+math.Log(r/r0)/beta) - 273.15
}

func main() {
	fmt.Println("   C       R     V_out  code  read back")
	for _, celsius := range []int{-20, 0, 25, 50, 75, 100} {
		r := resistance(float64(celsius))
		v := vref * r0 / (r0 + r)
		code := int(v / vref * 4096)
		fmt.Printf("%4d %9.1f  %.4f  %4d  %7.2f\n", celsius, r, v, code, temperature(code))
	}
	code := int(vref * r0 / (r0 + resistance(25)) / vref * 4096)
	fmt.Printf("near 25 C one count is %.4f degrees\n", temperature(code+1)-temperature(code))
	r := resistance(-20)
	fmt.Printf("at -20 C the ADC sees %.0f ohms of source: add the 100 nF capacitor\n", r*r0/(r+r0))
}
