// How long a program takes: t = N CPI / f, the instruction count times the average clock cycles per
// instruction over the clock frequency. The average CPI is each class's CPI weighted by its share of the
// instructions. Amdahl's law: speeding up a fraction p of the work s times speeds up the whole only
// 1 / ((1 - p) + p / s), never more than 1 / (1 - p) however many cores share the work.
package main

import "fmt"

func main() {
	names := []string{"ALU", "load and store", "branch", "multiply and divide"}
	shares := []float64{0.50, 0.30, 0.15, 0.05}
	cpis := []float64{1.0, 1.5, 2.0, 4.0}
	cpi := 0.0
	for i := range shares {
		cpi += shares[i] * cpis[i]
	}
	fmt.Printf("average CPI of the mix: %.2f\n", cpi)
	for i, name := range names {
		fmt.Printf("  %s: %.0f %% of instructions, %.1f %% of the cycles\n", name, shares[i]*100, shares[i]*cpis[i]/cpi*100)
	}
	n := 2.0e9
	cores := []string{"core A at 1.5 GHz", "core B at 2.0 GHz, CPI 1.9", "core C at 1.2 GHz, CPI 1.1"}
	freqs := []float64{1.5e9, 2.0e9, 1.2e9}
	ccpi := []float64{cpi, 1.9, 1.1}
	for i, core := range cores {
		fmt.Printf("2 billion instructions on %s: %.3f s\n", core, n*ccpi[i]/freqs[i])
	}
	fmt.Println("Amdahl's law, speed-up on n cores when a fraction p runs in parallel:")
	fmt.Println("     p       2       4       8      16      64    1024   limit")
	for _, p := range []float64{0.50, 0.90, 0.95, 0.99} {
		fmt.Printf("  %.2f", p)
		for _, count := range []int{2, 4, 8, 16, 64, 1024} {
			fmt.Printf(" %7.2f", 1/((1-p)+p/float64(count)))
		}
		fmt.Printf(" %7.1f\n", 1/(1-p))
	}
	fmt.Printf("a loop taking 60 %% of the time made 10 times faster: %.2f times faster overall\n", 1/(0.4+0.6/10))
}
