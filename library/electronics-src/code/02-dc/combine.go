// Series and parallel resistors, and voltage and current dividers, with and without a load.
package main

import "fmt"

func series(rs ...float64) float64 {
	total := 0.0
	for _, r := range rs {
		total += r
	}
	return total
}

// parallel adds the conductances.
func parallel(rs ...float64) float64 {
	g := 0.0
	for _, r := range rs {
		g += 1 / r
	}
	return 1 / g
}

// divider is V_out = V_in R2 / (R1 + R2), with nothing drawing current from the output.
func divider(vin, r1, r2 float64) float64 { return vin * r2 / (r1 + r2) }

func main() {
	rs := []float64{1000.0, 2200.0, 4700.0}
	fmt.Printf("1k, 2.2k and 4.7k: %.0f ohm in series, %.1f ohm in parallel\n", series(rs...), parallel(rs...))
	fmt.Printf("10k in parallel with 1k: %.1f ohm; two 10k: %.1f ohm\n", parallel(10e3, 1e3), parallel(10e3, 10e3))
	fmt.Printf("5 V on 10k over 4.7k: %.3f V\n", divider(5.0, 10e3, 4.7e3))
	for _, load := range []float64{0.0, 1e6, 220e3, 100e3} {
		// A load sits in parallel with the lower resistor.
		bottom, name := 100e3, "no load"
		if load != 0 {
			bottom, name = parallel(100e3, load), fmt.Sprintf("a %.0fk load", load/1e3)
		}
		fmt.Printf("4.2 V on 100k over 100k with %s: %.3f V\n", name, divider(4.2, 100e3, bottom))
	}
	i, r1, r2 := 3e-3, 1e3, 2e3
	fmt.Printf("%.0f mA into 1k and 2k in parallel: %.3f mA through 1k, %.3f mA through 2k\n", i*1e3,
		i*r2/(r1+r2)*1e3, i*r1/(r1+r2)*1e3)
}
