// Characteristic impedance from the shape of the conductors.
package main

import (
	"fmt"
	"math"
)

const (
	c0   = 299792458.0   // speed of light in vacuum, m/s
	eta0 = 376.730313668 // impedance of free space, ohm
)

// microstrip returns the effective permittivity and Z0 of a thin microstrip (Hammerstad and Wheeler).
func microstrip(w, h, er float64) (eEff, z0 float64) {
	u := w / h
	eEff = (er+1)/2 + (er-1)/2/math.Sqrt(1+12/u)
	if u <= 1 {
		return eEff, 60 / math.Sqrt(eEff) * math.Log(8/u+u/4)
	}
	return eEff, 120 * math.Pi / (math.Sqrt(eEff) * (u + 1.393 + 0.667*math.Log(u+1.444)))
}

// microstripWidth gives the strip width for a wanted Z0: the inverse of the formulas above.
func microstripWidth(z0, h, er float64) float64 {
	a := z0/60*math.Sqrt((er+1)/2) + (er-1)/(er+1)*(0.23+0.11/er)
	b := 377 * math.Pi / (2 * z0 * math.Sqrt(er))
	u := 8 * math.Exp(a) / (math.Exp(2*a) - 2)
	if u > 2 {
		u = 2 / math.Pi * (b - 1 - math.Log(2*b-1) + (er-1)/(2*er)*(math.Log(b-1)+0.39-0.61/er))
	}
	return u * h
}

// ipcMicrostrip is the IPC-2141 approximation, which includes the copper thickness t.
func ipcMicrostrip(w, h, t, er float64) float64 {
	return 87 / math.Sqrt(er+1.41) * math.Log(5.98*h/(0.8*w+t))
}

// striplineWidth is the width of a thin strip centred between planes b apart, for a wanted Z0.
func striplineWidth(z0, b, er float64) float64 {
	x := 30*math.Pi/(math.Sqrt(er)*z0) - 0.441
	if math.Sqrt(er)*z0 < 120 {
		return x * b
	}
	return (0.85 - math.Sqrt(0.6-x)) * b
}

func coax(dOuter, dInner, er float64) float64 {
	return eta0 / (2 * math.Pi * math.Sqrt(er)) * math.Log(dOuter/dInner)
}

func main() {
	er, h := 4.3, 0.2e-3
	w := microstripWidth(50, h, er)
	eEff, z0 := microstrip(w, h, er)
	v := c0 / math.Sqrt(eEff)
	fmt.Printf("microstrip on FR-4 (er %.1f, h %.2f mm): 50 ohm needs w = %.3f mm\n", er, h*1e3, w*1e3)
	fmt.Printf("  check: er_eff %.3f, Z0 %.1f ohm; IPC-2141 with 35 um copper gives %.1f ohm\n",
		eEff, z0, ipcMicrostrip(w, h, 35e-6, er))
	fmt.Printf("  per metre: L %.1f nH, C %.1f pF, delay %.2f ns\n", z0/v*1e9, 1/(z0*v)*1e12, 1/v*1e9)
	fmt.Printf("stripline (er %.1f, planes 0.50 mm apart): 50 ohm needs w = %.3f mm\n",
		er, striplineWidth(50, 0.5e-3, er)*1e3)
	fmt.Printf("coax (er 2.25, d 0.90 mm, D 2.95 mm): Z0 %.1f ohm\n", coax(2.95, 0.90, 2.25))
}
