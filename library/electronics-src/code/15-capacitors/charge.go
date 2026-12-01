// What a capacitor holds. Plates of area A a distance d apart, with a dielectric of relative
// permittivity er between them, make C = eps0 er A / d. The charge is Q = C V and the energy C V^2 / 2,
// and a current I = C dV/dt flows only while the voltage changes. In parallel capacitances add; in
// series their reciprocals add, and the smallest takes the largest share of the voltage.
package main

import "fmt"

func main() {
	eps0 := 8.854e-12 // F/m
	plates := []string{"1 cm2 in air, 1 mm apart", "1 cm2 of polypropylene film, 10 um thick",
		"10 x 10 cm of board planes, 0.1 mm of FR-4"}
	ers := []float64{1.0, 2.2, 4.3}
	areas := []float64{1.0, 1.0, 100.0}
	gaps := []float64{1.0, 0.01, 0.1}
	fmt.Println("parallel plates:")
	for i, name := range plates {
		c := eps0 * ers[i] * areas[i] * 1e-4 / (gaps[i] * 1e-3) // area in cm^2, gap in mm
		fmt.Printf("  %s: %.2f pF\n", name, c*1e12)
	}
	fmt.Println("charge and energy:")
	names := []string{"100 uF", "10 uF", "4700 uF", "1 F"}
	cs := []float64{100e-6, 10e-6, 4700e-6, 1.0}
	vs := []float64{12.0, 400.0, 50.0, 2.7}
	for i, name := range names {
		fmt.Printf("  %-7s at %5.1f V: Q %8.1f mC, E %7.4f J\n", name, vs[i], cs[i]*vs[i]*1e3, cs[i]*vs[i]*vs[i]/2)
	}
	fmt.Printf("1 nF swung through 3.3 V in 2 ns draws %.2f A while it swings\n", 1e-9*3.3/2e-9)
	fmt.Printf("1 mA into 1 uF ramps it at %.1f V/ms\n", 1e-3/1e-6/1000)
	a, b := 10e-6, 22e-6
	fmt.Printf("10 uF and 22 uF: %.3f uF in parallel, %.3f uF in series\n", (a+b)*1e6, a*b/(a+b)*1e6)
	total := 12.0
	fmt.Printf("in series across %.0f V the 10 uF takes %.3f V and the 22 uF %.3f V\n", total, total*b/(a+b), total*a/(a+b))
}
