// A coil on a magnetic core. The core is a magnetic circuit: a winding of N turns drives a flux
// through the core's reluctance R = l / (mu0 mu_r A), and L = N^2 / R, or L = A_L N^2 with A_L the
// inductance per turn squared. A small air gap adds a large reluctance, so the effective
// permeability falls to mu_r / (1 + mu_r l_g / l_e), and the core takes far more current before the
// flux density B = L I / (N A) reaches saturation. Core loss per volume follows Steinmetz,
// P = k f^alpha B^beta.
package main

import (
	"fmt"
	"math"
)

func main() {
	pi := math.Pi
	mu0 := 4e-7 * pi
	ae, le, mur, bsat := 40e-6, 60e-3, 2400.0, 0.35 // m^2, m, relative permeability, T
	target := 100e-6                                // H
	fmt.Println("a ferrite core, 40 mm2 across, 60 mm round, mu_r 2400, saturating at 0.35 T:")
	for _, gap := range []float64{0.0, 0.2e-3, 0.5e-3, 1.0e-3} {
		mue := mur / (1 + mur*gap/le)
		al := mu0 * mue * ae / le
		turns := int(math.Ceil(math.Sqrt(target / al)))
		n := float64(turns)
		ell := al * n * n
		isat := bsat * n * ae / ell
		fmt.Printf("  gap %.1f mm: mu_e %7.1f, A_L %7.1f nH, %3d turns for %6.1f uH, saturates at %6.3f A, stores %7.1f uJ\n",
			gap*1000, mue, al*1e9, turns, ell*1e6, isat, ell*isat*isat/2*1e6)
	}
	k, alpha, beta := 1.27e-6, 1.3, 2.6 // illustrative constants: mW/cm3 with f in kHz and B in mT
	fmt.Println("core loss, P = k f^alpha B^beta:")
	fs := []int{100, 200, 100, 400}
	bs := []int{100, 100, 200, 50}
	for i := range fs {
		loss := k * math.Pow(float64(fs[i]), alpha) * math.Pow(float64(bs[i]), beta)
		fmt.Printf("  %3d kHz, %3d mT peak: %7.1f mW/cm3, %.3f W in 2.4 cm3\n", fs[i], bs[i], loss, loss*2.4/1000)
	}
}
