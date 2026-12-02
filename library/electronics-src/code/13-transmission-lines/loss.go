// Skin depth and the two losses of a 50 ohm microstrip on FR-4.
package main

import (
	"fmt"
	"math"
)

const (
	c0    = 299792458.0
	mu0   = 4e-7 * math.Pi // permeability of free space, H/m
	sigma = 5.8e7          // conductivity of copper, S/m
)

var db = 20 / math.Log(10) // decibels per neper

func skinDepth(f float64) float64 {
	return 1 / math.Sqrt(math.Pi*f*mu0*sigma)
}

// microstripLoss returns the conductor and dielectric attenuation in dB per metre.
func microstripLoss(f, w, z0, er, eEff, tanD float64) (ac, ad float64) {
	rs := math.Sqrt(math.Pi * f * mu0 / sigma) // surface resistance, ohm per square
	alphaC := rs / (z0 * w)
	k0 := 2 * math.Pi * f / c0
	alphaD := k0 * er * (eEff - 1) * tanD / (2 * math.Sqrt(eEff) * (er - 1))
	return db * alphaC, db * alphaD
}

func main() {
	w, z0, er, eEff, tanD := 0.389e-3, 50.2, 4.3, 3.266, 0.02
	fmt.Println("50 ohm microstrip, w 0.389 mm on FR-4 (er 4.3, tan d 0.02):")
	for _, f := range []float64{0.1e9, 1e9, 5e9, 10e9} {
		ac, ad := microstripLoss(f, w, z0, er, eEff, tanD)
		fmt.Printf("  %.1f GHz: skin depth %.2f um, conductor %.2f dB/m, dielectric %.2f dB/m, 250 mm loses %.2f dB\n",
			f/1e9, skinDepth(f)*1e6, ac, ad, (ac+ad)*0.25)
	}
}
