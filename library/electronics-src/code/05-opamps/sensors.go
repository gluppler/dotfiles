// A photodiode's transimpedance amplifier, and an instrumentation amplifier reading a load cell.
package main

import "fmt"

func main() {
	rf, rail := 1e6, 3.3
	for _, iP := range []float64{10e-9, 100e-9, 1e-6, 5e-6} {
		v := iP * rf
		if v <= rail {
			fmt.Printf("photodiode %5.0f nA through 1M: %.3f V\n", iP*1e9, v)
		} else {
			fmt.Printf("photodiode %5.0f nA through 1M: %.3f V asked, clipped at %.1f V\n", iP*1e9, v, rail)
		}
	}
	for _, rg := range []float64{49.4, 499.0, 5490.0} {
		fmt.Printf("AD620 with R_G %6.1f ohm: gain %6.1f\n", rg, 1+49.4e3/rg)
	}
	// A 2 mV/V load cell, 5 V across it, 10 kg full scale.
	sensitivity, excitation, capacity := 2e-3, 5.0, 10.0
	rg := 499.0
	gain := 1 + 49.4e3/rg
	for _, kg := range []float64{0.0, 2.5, 10.0} {
		vIn := sensitivity * excitation * kg / capacity
		fmt.Printf("load cell at %4.1f kg: %.3f mV in, %.4f V out at gain %.1f\n", kg, vIn*1e3, vIn*gain, gain)
	}
}
