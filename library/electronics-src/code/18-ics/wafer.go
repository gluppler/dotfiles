// Dies per wafer, yield and cost. A round wafer of diameter d holds about N = pi (d/2)^2 / A - pi d / sqrt(2 A)
// dies of area A; the second term counts the partial dies lost round the edge. Random defects, D0 per unit area,
// spoil dies. With defects that cluster, the yield is Y = (1 + D0 A / alpha)^-alpha with alpha about 2; the
// Poisson model, which assumes no clustering, gives the lower Y = exp(-D0 A). Each good die costs the wafer's
// price over N Y, so the cost of a die grows faster than its area. Moore's law: the transistors on a chip
// doubled about every two years, N(t) = N0 2^((t - t0) / 2).
package main

import (
	"fmt"
	"math"
)

func main() {
	d, wafer, d0 := 300.0, 17000.0, 0.001
	areas := []float64{25.0, 100.0, 200.0, 400.0, 800.0}
	cost := make([]float64, len(areas))
	fmt.Println("300 mm wafer costing 17000 dollars, 0.1 defects per square cm:")
	fmt.Println("    area   dies   yield  Poisson   good dies   dollars per good die")
	for i, area := range areas {
		dies := int(math.Pi*math.Pow(d/2, 2)/area - math.Pi*d/math.Sqrt(2*area))
		y := math.Pow(1+d0*area/2, -2)
		poisson := math.Exp(-d0 * area)
		good := float64(dies) * y
		cost[i] = wafer / good
		fmt.Printf("  %4.0f mm2 %5d %6.1f %% %6.1f %% %10.1f %10.2f\n", area, dies, y*100, poisson*100, good, wafer/good)
	}
	mono := (cost[4] + 120) / 0.99
	chiplets := (4*cost[2] + 260) / 0.97
	fmt.Printf("one 800 mm2 die in a $120 package, 99 %% assembly yield: %.2f dollars\n", mono)
	fmt.Printf("four tested 200 mm2 chiplets in a $260 package, 97 %% assembly yield: %.2f dollars\n", chiplets)
	fmt.Println("Moore's law, doubling every two years from 2300 transistors in 1971:")
	for year := 1971; year <= 2021; year += 10 {
		fmt.Printf("  %d: %.0f\n", year, 2300*math.Pow(2, float64(year-1971)/2))
	}
}
