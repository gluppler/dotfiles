// Impedance seen through a length of lossless line, stubs, and a quarter-wave transformer.
package main

import (
	"fmt"
	"math"
	"math/cmplx"
)

// zIn looks into a line of impedance z0 and electrical length theta (radians) ending in zl.
func zIn(zl complex128, z0, theta float64) complex128 {
	t := complex(math.Tan(theta), 0)
	z := complex(z0, 0)
	return z * (zl + 1i*z*t) / (z + 1i*zl*t)
}

// tidy rounds away the -0.0 that floating point leaves near zero.
func tidy(x float64) float64 {
	if math.Abs(x) < 0.005 {
		return 0
	}
	return x
}

func show(z complex128) string {
	re, im := tidy(real(z)), tidy(imag(z))
	sign := "+"
	if im < 0 {
		sign = "-"
	}
	return fmt.Sprintf("%.1f%s%.1fj ohm", re, sign, math.Abs(im))
}

func main() {
	z0 := 50.0
	fmt.Println("100 ohm load on a 50 ohm line, seen from the other end:")
	for eighths := 1; eighths <= 4; eighths++ {
		fmt.Printf("  %d/8 wavelength: %s\n", eighths, show(zIn(100, z0, math.Pi*float64(eighths)/4)))
	}
	fmt.Printf("short-circuited stub, 1/8 wavelength: %s\n", show(complex(0, z0*math.Tan(math.Pi/4))))
	fmt.Printf("open-circuited stub, 1/8 wavelength: %s\n", show(complex(0, -z0/math.Tan(math.Pi/4))))

	z1 := math.Sqrt(z0 * 100)
	fmt.Printf("quarter-wave transformer from 100 ohm to 50 ohm: %.2f ohm\n", z1)
	for tenths := 6; tenths <= 14; tenths += 2 {
		z := zIn(100, z1, math.Pi/2*float64(tenths)/10)
		g := (z - complex(z0, 0)) / (z + complex(z0, 0))
		fmt.Printf("  at %.1f f0: |gamma| %.3f\n", float64(tenths)/10, cmplx.Abs(g))
	}
	gm := 0.1
	ratio := gm / math.Sqrt(1-gm*gm) * 2 * math.Sqrt(z0*100) / math.Abs(100-z0)
	fmt.Printf("  bandwidth for |gamma| below %.1f: %.1f %%\n", gm, (2-4/math.Pi*math.Acos(ratio))*100)
}
