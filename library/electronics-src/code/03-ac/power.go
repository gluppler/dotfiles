// Real, reactive and apparent power in a load with a phase angle, and correcting its power factor.
package main

import (
	"fmt"
	"math"
)

func main() {
	v, f := 230.0, 50.0
	zRe, zIm := 40.0, 30.0 // a motor-like load, resistive and inductive
	z := math.Hypot(zRe, zIm)
	phi := math.Atan2(zIm, zRe)
	i := v / z
	p, q, s := v*i*math.Cos(phi), v*i*math.Sin(phi), v*i
	fmt.Printf("%.0f V RMS across %.0f + %.0fj ohm: %.2f A, current lags by %.2f deg\n", v, zRe, zIm, i, phi*180/math.Pi)
	fmt.Printf("  P %.1f W, Q %.1f var, S %.1f VA, power factor %.3f\n", p, q, s, p/s)
	capacitance := q / (2 * math.Pi * f * v * v) // a capacitor whose reactive power cancels Q
	fmt.Printf("  %.1f uF across it supplies the %.1f var; the line current falls to %.2f A\n", capacitance*1e6, q, p/v)
	loads := []struct {
		name  string
		angle float64
	}{{"a resistor", 0.0}, {"an ideal inductor", 90.0}, {"equal R and X", 45.0}}
	for _, k := range loads {
		fmt.Printf("  %s: power factor %.3f\n", k.name, math.Cos(k.angle*math.Pi/180))
	}
}
