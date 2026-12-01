// How a capacitor's build sets its value. An MLCC with n electrodes is n - 1 thin capacitors in
// parallel, C = eps0 er A (n - 1) / d. Three parts worked out from their layer thickness and
// dielectric constant, with the field each layer sees at rated voltage. Then aluminium oxide, grown
// about 1.4 nm thick for every volt it is formed at, on foil etched to many times its flat area.
package main

import (
	"fmt"
	"math"
)

func main() {
	eps0 := 8.854e-12 // F/m
	names := []string{"100 pF C0G 0402", "100 nF X7R 0402", "10 uF X5R 0603"}
	targets := []float64{100e-12, 100e-9, 10e-6}
	ers := []int{30, 2500, 3500}
	ds := []float64{10.0, 3.0, 1.0}
	areas := []float64{0.18, 0.18, 0.72}
	metals := []float64{1.0, 1.0, 0.7}
	volts := []float64{50, 16, 6.3}
	fmt.Println("part                  er    d um  layers  stack mm  field at rating")
	for i, name := range names {
		layer := eps0 * float64(ers[i]) * areas[i] * 1e-6 / (ds[i] * 1e-6) // one dielectric layer
		gaps := int(math.Ceil(targets[i] / layer))
		stack := float64(gaps) * (ds[i] + metals[i]) / 1000
		fmt.Printf("%-20s %5d  %5.1f  %6d  %8.3f  %5.2f V/um\n", name, ers[i], ds[i], gaps, stack, volts[i]/ds[i])
	}
	er, nm := 9.8, 1.4 // aluminium oxide: dielectric constant, and thickness per formation volt
	fmt.Println("aluminium electrolytic foil, oxide formed at V_f:")
	formed := []int{10, 35, 100, 450}
	gains := []int{100, 80, 40, 20}
	for i, vf := range formed {
		d := float64(vf) * nm * 1e-9
		flat := eps0 * er * 1e-4 / d // F per cm^2 of flat foil
		fmt.Printf("  V_f %3d V: oxide %5.1f nm, %7.2f nF/cm2 flat, %6.3f uF/cm2 etched to %dx the area\n", vf, d*1e9,
			flat*1e9, flat*float64(gains[i])*1e6, gains[i])
	}
}
