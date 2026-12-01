// Reflection coefficient, VSWR, return loss and mismatch loss of a load.
package main

import (
	"fmt"
	"math"
	"math/cmplx"
)

// reflection describes what a load zl does to a wave arriving on a line of impedance z0.
func reflection(zl complex128, z0 float64) (gamma complex128, vswr, returnLoss, mismatchLoss float64) {
	z := complex(z0, 0)
	gamma = (zl - z) / (zl + z)
	mag := cmplx.Abs(gamma)
	vswr = (1 + mag) / (1 - mag)
	returnLoss = -20 * math.Log10(mag)
	mismatchLoss = -10 * math.Log10(1-mag*mag)
	return
}

func main() {
	for _, zl := range []complex128{75, 100, complex(30, -40), complex(50, 50)} {
		gamma, vswr, rl, ml := reflection(zl, 50)
		angle := math.Atan2(imag(gamma)+0.0, real(gamma)) * 180 / math.Pi
		sign := "+"
		if imag(zl) < 0 {
			sign = "-"
		}
		fmt.Printf("ZL %.0f%s%.0fj ohm: |gamma| %.3f at %.1f deg, VSWR %.2f, return loss %.1f dB, mismatch loss %.2f dB\n",
			real(zl), sign, math.Abs(imag(zl)), cmplx.Abs(gamma), angle, vswr, rl, ml)
	}
}
