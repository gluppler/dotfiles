// Capacitors across the mains. An X2 capacitor between line and neutral keeps its charge when the
// plug is pulled, so a bleeder resistor drains it: V(t) = V0 e^(-t / R C). The older rule of IEC
// 60950-1 was a time constant RC of at most 1 s. A Y2 capacitor from line to earth passes a leakage
// current I = 2 pi f C V into the earth wire, which safety standards cap.
package main

import (
	"fmt"
	"math"
)

func main() {
	pi := math.Pi
	vrms, f, c := 230.0, 50.0, 470e-9
	peak := vrms * math.Sqrt(2)
	fmt.Printf("230 V mains peaks at %.1f V; 470 nF of X2 carries %.2f mA while plugged in, and needs R <= %.3f Mohm for "+
		"RC <= 1 s\n", peak, 2*pi*f*c*vrms*1e3, 1/c/1e6)
	for _, r := range []float64{1.0e6, 2.0e6, 3.3e6} {
		tau := r * c
		verdict := "fails"
		if tau <= 1.0 {
			verdict = "meets"
		}
		fmt.Printf("  %.1f Mohm: RC %.3f s (%s the rule), under 60 V after %.2f s, %.2f mW wasted while plugged in\n",
			r/1e6, tau, verdict, tau*math.Log(peak/60), vrms*vrms/r*1e3)
	}
	fmt.Printf("  2.0 Mohm as two 1.0 Mohm in series: %.1f V peak across each\n", peak/2)
	for _, cy := range []float64{1e-9, 2.2e-9, 4.7e-9} {
		fmt.Printf("Y2 of %.1f nF from line to earth: %6.1f uA into the earth wire\n", cy*1e9, 2*pi*f*cy*vrms*1e6)
	}
}
