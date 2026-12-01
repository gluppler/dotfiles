// A real inductor: its inductance, the resistance of its wire in series, and the capacitance between
// its turns across both, Z = (R + j w L) / (1 - w^2 L C + j w R C). Below its self-resonant frequency
// f0 = 1 / (2 pi sqrt(L C)) it acts as an inductor; above, as a capacitor. Q = w L / R says how little
// it loses, with R the resistance at the working frequency, which skin effect and core loss make far
// larger than the DC resistance. Current crowds to the surface of a wire within a skin depth
// d = sqrt(rho / (pi f mu)), so only an outer ring of a thick wire carries it, and its resistance rises.
package main

import (
	"fmt"
	"math"
)

func main() {
	pi := math.Pi
	// name, L, DC resistance, resistance where it is used, that frequency, capacitance across it
	names := []string{"100 nH wirewound chip", "10 uH shielded power", "1 mH drum"}
	ells := []float64{100e-9, 10e-6, 1e-3}
	rs := []float64{0.08, 0.025, 2.5}
	racs := []float64{0.6, 1.8, 2.5}
	fuses := []float64{1e8, 1e6, 1e4}
	cs := []float64{0.05e-12, 4e-12, 8e-12}
	fmt.Println("part                    f0 MHz   Q where used      |Z| at 100 kHz   1 MHz      10 MHz    100 MHz")
	for i := range names {
		f0 := 1 / (2 * pi * math.Sqrt(ells[i]*cs[i]))
		fmt.Printf("%-22s %8.2f %6.1f at %5.2f MHz", names[i], f0/1e6, 2*pi*fuses[i]*ells[i]/racs[i], fuses[i]/1e6)
		for _, fq := range []float64{1e5, 1e6, 1e7, 1e8} {
			w := 2 * pi * fq
			nr, ni, dr, di := rs[i], w*ells[i], 1-w*w*ells[i]*cs[i], w*rs[i]*cs[i]
			kind := "C"
			if ni*dr-nr*di > 0 {
				kind = "L"
			}
			fmt.Printf(" %10.2f%s", math.Hypot(nr, ni)/math.Hypot(dr, di), kind)
		}
		fmt.Println()
	}
	rho, mu0 := 1.72e-8, 4e-7*pi // copper, ohm m; H/m
	radius := 0.5e-3             // a 1 mm wire
	fmt.Println("copper skin depth, and the resistance of 1 mm wire against its DC value:")
	for _, fq := range []float64{50.0, 1e4, 1e5, 1e6, 1e7, 1e8} {
		depth := math.Sqrt(rho / (pi * fq * mu0))
		inner := math.Max(radius-depth, 0.0)
		ratio := radius * radius / (radius*radius - inner*inner)
		fmt.Printf("  %11.0f Hz: %8.2f um, x%6.2f\n", fq, depth*1e6, ratio)
	}
}
