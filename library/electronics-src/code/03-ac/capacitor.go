// Charge, current and energy in a capacitor, parallel plates, and capacitors combined.
package main

import "fmt"

// eps0 is the permittivity of free space, farads per metre.
var eps0 = 8.854187817e-12

// plates is C = eps0 eps_r A / d.
func plates(epsR, area, gap float64) float64 { return eps0 * epsR * area / gap }

// series combines capacitors like resistors in parallel.
func series(a, b float64) float64 { return 1 / (1/a + 1/b) }

func main() {
	c, v := 100e-9, 5.0
	fmt.Printf("100 nF at %.0f V: q = %.3f uC, W = %.3f uJ\n", v, c*v*1e6, 0.5*c*v*v*1e6)
	rates := []struct {
		name string
		slew float64
	}{{"1 V/ms", 1e3}, {"1 V/us", 1e6}, {"1 V/ns", 1e9}}
	for _, r := range rates {
		fmt.Printf("  changing at %s takes i = C dv/dt = %.1f mA\n", r.name, c*r.slew*1e3)
	}
	farad, volts := 1.0, 2.7
	fmt.Printf("a 1 F supercapacitor at 2.7 V holds %.3f J\n", 0.5*farad*volts*volts)
	cases := []struct {
		name             string
		epsR, area, gap float64
	}{
		{"1 cm^2 in air, 1 mm apart", 1.0, 1e-4, 1e-3},
		{"1 cm^2 pad over 1.6 mm FR-4", 4.5, 1e-4, 1.6e-3},
		{"100 cm^2 of planes 0.1 mm apart", 4.3, 1e-2, 0.1e-3},
	}
	for _, k := range cases {
		fmt.Printf("%s: %.2f pF\n", k.name, plates(k.epsR, k.area, k.gap)*1e12)
	}
	big, small := 10e-6, 100e-9
	fmt.Printf("10 uF in parallel with 100 nF: %.2f uF\n", (big+small)*1e6)
	fmt.Printf("1 uF in series with 1 uF: %.2f uF; 100 nF in series with 10 nF: %.2f nF\n", series(1e-6, 1e-6)*1e6,
		series(100e-9, 10e-9)*1e9)
}
