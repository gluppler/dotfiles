// The diode equation, an LED's series resistor, and a rectifier's ripple.
package main

import (
	"fmt"
	"math"
)

var boltzmann, charge = 1.380649e-23, 1.602176634e-19

// e12 holds the standard resistor values in each decade.
var e12 = []float64{10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82}

// thermalVoltage is V_T = k T / q.
func thermalVoltage(celsius float64) float64 { return boltzmann * (celsius + 273.15) / charge }

// diodeCurrent is I = I_S (e^(V / (n V_T)) - 1).
func diodeCurrent(v, iS, n, vt float64) float64 { return iS * (math.Exp(v/(n*vt)) - 1) }

// diodeVoltage is the diode equation solved for V.
func diodeVoltage(i, iS, n, vt float64) float64 { return n * vt * math.Log(i/iS+1) }

// standardAbove is the smallest E12 value at least r, so the current comes out no larger than asked.
func standardAbove(r float64) float64 {
	decade := 1.0
	for decade*10 <= r {
		decade *= 10
	}
	for _, e := range e12 {
		if e*decade/10 >= r {
			return e * decade / 10
		}
	}
	return 10 * decade
}

func main() {
	vt := thermalVoltage(25.0)
	fmt.Printf("V_T: %.2f mV at 25 C, %.2f mV at 85 C\n", vt*1e3, thermalVoltage(85.0)*1e3)
	iS, n := 2.52e-9, 1.752 // a small-signal silicon diode
	for _, v := range []float64{0.4, 0.5, 0.6, 0.7} {
		fmt.Printf("  %.1f V forward: %9.4f mA\n", v, diodeCurrent(v, iS, n, vt)*1e3)
	}
	for _, i := range []float64{0.1e-3, 1e-3, 10e-3} {
		fmt.Printf("  %4.1f mA needs %.4f V\n", i*1e3, diodeVoltage(i, iS, n, vt))
	}
	ten := 10.0
	fmt.Printf("  each tenfold current adds n V_T ln 10 = %.1f mV\n", n*vt*math.Log(ten)*1e3)
	for _, k := range [][3]float64{{5.0, 2.0, 10e-3}, {3.3, 2.0, 5e-3}, {3.3, 3.0, 10e-3}} {
		supply, vf, amps := k[0], k[1], k[2]
		r := (supply - vf) / amps
		std := standardAbove(r)
		fmt.Printf("LED at %.1f V from %.1f V for %.0f mA: %.0f ohm, use %.0f ohm for %.2f mA, %.1f mW in it\n", vf,
			supply, amps*1e3, r, std, (supply-vf)/std*1e3, (supply-vf)*(supply-vf)/std*1e3)
	}
	for _, c := range []float64{2200e-6, 4700e-6, 10000e-6} {
		fmt.Printf("full-wave at 50 Hz, 1 A load, %.0f uF: ripple %.2f V\n", c*1e6, 1.0/(2*50.0*c))
	}
	amps, hertz, ripple := 0.5, 60.0, 1.0
	fmt.Printf("for 1 V of ripple at 0.5 A and 60 Hz: C = %.0f uF\n", amps/(2*hertz*ripple)*1e6)
}
