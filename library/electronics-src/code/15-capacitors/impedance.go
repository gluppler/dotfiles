// A real capacitor: its capacitance C in series with an inductance ESL, from its terminations and
// mounting, and a resistance ESR, from its plates and the losses of its dielectric:
// Z = ESR + j (w ESL - 1 / (w C)). Below the self-resonant frequency f0 = 1 / (2 pi sqrt(ESL C)) it acts
// as a capacitor, at f0 only the ESR is left, and above it acts as an inductor. The dissipation factor
// tan d = w C ESR is the share of energy lost each cycle.
package main

import (
	"fmt"
	"math"
)

func main() {
	pi := math.Pi
	names := []string{"10 nF with 1 nH", "100 nF X7R 0402", "1 uF X7R 0603", "10 uF X5R 0805",
		"100 uF aluminium can", "100 uF polymer"}
	cs := []float64{10e-9, 100e-9, 1e-6, 10e-6, 100e-6, 100e-6}
	esls := []float64{1.0e-9, 0.4e-9, 0.6e-9, 0.8e-9, 4.0e-9, 2.0e-9}
	esrs := []float64{0.050, 0.030, 0.010, 0.005, 0.150, 0.015}
	freqs := []float64{1e4, 1e5, 1e6, 1e7, 1e8}
	fmt.Println("part                   f0 MHz      10 kHz     100 kHz       1 MHz      10 MHz     100 MHz")
	for i, name := range names {
		f0 := 1 / (2 * pi * math.Sqrt(esls[i]*cs[i]))
		fmt.Printf("%-20s %8.3f", name, f0/1e6)
		for _, fq := range freqs {
			w := 2 * pi * fq
			x := w*esls[i] - 1/(w*cs[i])
			kind := "L"
			if x < 0 {
				kind = "C"
			}
			fmt.Printf(" %10.4f%s", math.Hypot(esrs[i], x), kind)
		}
		fmt.Println()
	}
	fmt.Println("ohms; C: still capacitive, L: past resonance")
	fmt.Println("dissipation factor at 120 Hz and at 1 kHz, tan d = w C ESR:")
	for i := 4; i < 6; i++ {
		fmt.Printf("  %s: %.2f%% and %.2f%%\n", names[i], 2*pi*120*cs[i]*esrs[i]*100, 2*pi*1e3*cs[i]*esrs[i]*100)
	}
}
