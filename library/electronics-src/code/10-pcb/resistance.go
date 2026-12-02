// Track resistance by counting squares: R = R_s L / w with R_s = rho / t, the voltage it drops
// and the power it wastes, and how much it rises as the copper warms.
package main

import "fmt"

func main() {
	rho, alpha := 1.72e-8, 0.00393 // copper: ohm m, and the rise per degree
	thick := 35e-6
	for ounces := 1; ounces <= 2; ounces++ {
		t := thick * float64(ounces)
		fmt.Printf("%d oz copper, %.0f um: R_s = rho / t = %.3f mohm per square\n", ounces, t*1e6, rho/t*1000)
	}
	sheet := rho / thick
	widths := []float64{0.15, 0.25, 0.5, 1.0, 3.0}
	lengths := []int{30, 100, 100, 100, 50}
	for k := range widths {
		squares := float64(lengths[k]) / widths[k]
		r := sheet * squares
		fmt.Printf("%4.2f mm by %3d mm: %4.0f squares, %6.1f mohm; at 1 A it drops %.3f V and turns %6.1f mW to heat\n",
			widths[k], lengths[k], squares, r*1000, r, r*1000)
	}
	length, w := 100.0, 0.25
	r := sheet * length / w
	for _, rise := range []int{10, 20, 40} {
		fmt.Printf("the 0.25 mm track %2d C warmer: %.1f mohm, %.1f%% more\n", rise, r*(1+alpha*float64(rise))*1000,
			alpha*float64(rise)*100)
	}
}
