// Regulators: a linear regulator's heat and efficiency; a synchronous buck converter run step by
// step through its switching cycles, against D V_in and the ripple formulas; and boost duty cycles.
package main

import "fmt"

func main() {
	vin, vout, load := 12.0, 3.3, 1.0
	fmt.Printf("linear, %.0f V to %.1f V at %.0f A: %.1f W of heat, %.1f%% efficient\n", vin, vout, load,
		(vin-vout)*load, vout/vin*100)
	fs, inductor, capacitor, resistor := 500e3, 10e-6, 100e-6, 3.3 // 500 kHz, 10 uH, 100 uF, a 1 A load
	d := vout / vin
	steps := 40                       // time steps in each switching period
	on := int(d*float64(steps) + 0.5) // steps with the switch on: 11, so D = 0.275 exactly
	dt := 1 / fs / float64(steps)
	il, vc := 0.0, 0.0
	var low, high, vLow, vHigh, total float64
	fmt.Printf("buck at D = %.3f, from rest:\n", float64(on)/float64(steps))
	for period := 1; period <= 4000; period++ {
		low, high, vLow, vHigh, total = 1e9, -1e9, 1e9, -1e9, 0.0
		for k := 0; k < steps; k++ {
			vsw := 0.0 // the switch node: V_in, or ground through the lower switch
			if k < on {
				vsw = vin
			}
			il += (vsw - vc) / inductor * dt          // L di/dt = v_sw - v_out
			vc += (il - vc/resistor) / capacitor * dt // C dv/dt = i_L - v_out / R
			if il < low {
				low = il
			}
			if il > high {
				high = il
			}
			if vc < vLow {
				vLow = vc
			}
			if vc > vHigh {
				vHigh = vc
			}
			total += vc
		}
		switch period {
		case 50, 250, 500, 1000, 2000, 4000:
			fmt.Printf("  after %3.1f ms: V_out %.4f V, inductor current %.4f to %.4f A\n", float64(period)*2/1000,
				total/float64(steps), low, high)
		}
	}
	fmt.Printf("settled: V_out %.4f V against D V_in = %.4f V\n", total/float64(steps), float64(on)/float64(steps)*vin)
	fmt.Printf("inductor ripple %.4f A against (V_in - V_out) D / (f_s L) = %.4f A\n", high-low,
		(vin-vout)*d/(fs*inductor))
	fmt.Printf("output ripple %.3f mV against dI / (8 f_s C) = %.3f mV\n", (vHigh-vLow)*1000,
		(high-low)/(8*fs*capacitor)*1000)
	cell := 3.7
	for _, target := range []float64{5.0, 9.0, 12.0} {
		fmt.Printf("boost from a 3.7 V cell to %4.1f V: D = 1 - V_in / V_out = %.3f\n", target, 1-cell/target)
	}
}
