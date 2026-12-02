// Supply bounce, dV = L di/dt: the dip at a chip's supply pin when its current steps, for
// decoupling capacitors placed further and further away, against the droop of the capacitor's
// own charge.
package main

import "fmt"

func main() {
	perMM := 1e-9            // henries per millimetre of thin track, roughly, out and back
	step, rise := 0.1, 10e-9 // a 100 mA step in 10 ns
	supply, fast, lasting := 3.3, 1e-9, 50e-9
	fmt.Printf("a %.0f mA step in %.0f ns: di/dt = %.0f mA/ns\n", step*1000, rise*1e9, step/rise/1e6)
	for _, mm := range []int{2, 5, 10, 20, 50} {
		dip := float64(mm) * perMM * step / rise
		fmt.Printf("  %2d mm of path, %2.0f nH: the pin dips %5.0f mV, %4.1f%% of 3.3 V\n", mm, float64(mm)*perMM*1e9,
			dip*1000, dip/supply*100)
	}
	fmt.Printf("with 1 ns edges the 2 mm path dips %.0f mV: faster edges need shorter paths\n", 2*perMM*step/fast*1000)
	allowed := 0.05 * supply // 5% of the supply
	most := allowed / (step / rise)
	fmt.Printf("to stay within 5%%, %.0f mV, the path may be %.1f nH: no more than %d whole mm\n", allowed*1000, most*1e9,
		int(most/perMM))
	for _, c := range []float64{10e-9, 100e-9, 1e-6} {
		charge := step * lasting // the step lasting 50 ns
		fmt.Printf("%6.0f nF gives up %.0f nC in 50 ns and droops %6.1f mV\n", c*1e9, charge*1e9, charge/c*1000)
	}
}
