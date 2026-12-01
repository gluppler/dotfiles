// Resistors that measure. A platinum RTD follows the Callendar-Van Dusen equation,
// R = R0 (1 + A T + B T^2), with C (T - 100) T^3 added below 0 C; above 0 C the quadratic solves back
// for T. A strain gauge changes by dR / R = GF e, so little that it sits in a Wheatstone bridge: with
// x = GF e a quarter bridge gives V x / (4 (1 + x / 2)), a half bridge V x / 2 and a full bridge V x.
package main

import (
	"fmt"
	"math"
)

var R0, A, B, C = 100.0, 3.9083e-3, -5.775e-7, -4.183e-12 // Pt100 to IEC 60751

// The resistance of a Pt100 at t C.
func pt(t float64) float64 {
	r := 1 + A*t + B*t*t
	if t < 0 {
		r = r + C*(t-100)*t*t*t
	}
	return R0 * r
}

// No minus sign on a value that prints as 0.00.
func tidy(x float64) float64 {
	if math.Abs(x) < 0.005 {
		return 0.0
	}
	return x
}

func main() {
	alpha := (pt(100) - pt(0)) / (100 * pt(0))
	fmt.Printf("Pt100: alpha = (R100 - R0) / (100 R0) = %.6f per C\n", alpha)
	for _, t := range []float64{-40.0, 0.0, 25.0, 100.0, 200.0, 400.0} {
		line := R0 * (1 + alpha*t)
		fmt.Printf("  %6.1f C: %8.3f ohm; the straight line through 0 and 100 C gives %8.3f ohm, %5.2f C out\n", t, pt(t),
			line, tidy((line-pt(t))/(alpha*R0)))
	}
	for _, r := range []float64{110.0, 150.0, 200.0} {
		t := (-A + math.Sqrt(A*A-4*B*(1-r/R0))) / (2 * B)
		fmt.Printf("  %.1f ohm is %.2f C, and %.2f C gives back %.3f ohm\n", r, t, t, pt(t))
	}
	for _, amps := range []float64{1e-3, 5e-3} {
		watts := amps * amps * pt(0)
		fmt.Printf("  %.0f mA through it at 0 C: %.2f mW, reading %.2f C high in a mount that warms it 0.2 C per mW\n",
			amps*1e3, watts*1e3, watts*1e3*0.2)
	}
	gf, ohms, volts := 2.0, 350.0, 5.0
	fmt.Printf("strain gauge, %.0f ohm, gauge factor %.1f, bridge fed %.0f V; outputs in mV:\n", ohms, gf, volts)
	for _, micro := range []int{100, 500, 1000} {
		x := gf * float64(micro) * 1e-6
		quarter := volts * x / (4 * (1 + x/2))
		fmt.Printf("  %4d microstrain: dR %.3f ohm; quarter %.4f (%.2f%% under the straight line), half %.4f, full %.4f\n",
			micro, ohms*x, quarter*1e3, (volts*x/4-quarter)/(volts*x/4)*100, volts*x/2*1e3, volts*x*1e3)
	}
}
