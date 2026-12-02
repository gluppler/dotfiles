// Turning a hot life test into a failure rate. Chemistry speeds up with temperature, and the Arrhenius
// model gives the acceleration from the use temperature to the test temperature (both in kelvin):
// AF = exp(Ea / k (1 / T_use - 1 / T_test)). A test of n parts for t hours with no failures sets an upper bound
// on the failure rate at a chosen confidence: FIT = chi^2 / (2 n t AF) x 10^9 failures per billion hours, where
// chi^2 for no failures is -2 ln(1 - confidence). MTTF = 10^9 / FIT hours.
package main

import (
	"fmt"
	"math"
)

func main() {
	ea, kb := 0.7, 8.617333e-5
	parts, hours, ttest := 231.0, 1000.0, 125.0
	fmt.Println("231 parts for 1000 h at a 125 C junction, no failures, activation energy 0.7 eV")
	fmt.Println("  use     AF     device hours      FIT 60 %   FIT 90 %   MTTF at 60 %, years")
	for _, tuse := range []float64{40.0, 55.0, 70.0, 85.0} {
		af := math.Exp(ea / kb * (1/(tuse+273.15) - 1/(ttest+273.15)))
		dh := parts * hours * af
		fit60 := -2 * math.Log(1-0.60) / (2 * dh) * 1e9
		fit90 := -2 * math.Log(1-0.90) / (2 * dh) * 1e9
		fmt.Printf("  %.0f C %7.1f %15.0f %11.1f %10.1f %12.0f\n", tuse, af, dh, fit60, fit90, 1e9/fit60/8760)
	}
	af10 := math.Exp(ea / kb * (1/(55.0+273.15) - 1/(65.0+273.15)))
	fmt.Printf("10 C warmer, 55 to 65 C: %.2f times the failure rate\n", af10)
	fit := 20 * 51.0
	fmt.Printf("a board of 20 chips at 51 FIT each: %.0f FIT, MTBF %.0f h, %.2f %% chance of a failure in a year\n", fit, 1e9/fit,
		(1-math.Exp(-fit*8760/1e9))*100)
}
