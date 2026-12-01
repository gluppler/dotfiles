// A sine wave's numbers, and RMS found by averaging the square over one period.
package main

import (
	"fmt"
	"math"
)

// wave is one period of a wave of peak 1, at x from 0 to 1.
func wave(kind int, x float64) float64 {
	switch {
	case kind == 0:
		return math.Sin(2 * math.Pi * x)
	case kind == 1 && x < 0.5:
		return 1
	case kind == 1:
		return -1
	case x < 0.5:
		return 4*x - 1
	}
	return 3 - 4*x
}

// rms is the square root of the mean of v^2, by the midpoint rule.
func rms(kind, samples int) float64 {
	total := 0.0
	for k := 0; k < samples; k++ {
		x := wave(kind, (float64(k)+0.5)/float64(samples))
		total += x * x
	}
	return math.Sqrt(total / float64(samples))
}

func main() {
	vRms, f := 230.0, 50.0
	vP := vRms * math.Sqrt(2)
	fmt.Printf("mains, %.0f V RMS at %.0f Hz: V_p %.1f V, V_pp %.1f V, omega %.2f rad/s, T %.0f ms\n", vRms, f, vP,
		2*vP, 2*math.Pi*f, 1/f*1e3)
	phase := 30.0
	for _, t := range []float64{0.0, 2.5e-3, 5e-3, 10e-3} {
		fmt.Printf("  with a %.0f deg phase, at %.1f ms: %.1f V\n", phase, t*1e3,
			vP*math.Sin(2*math.Pi*f*t+phase*math.Pi/180))
	}
	exact := []float64{1 / math.Sqrt(2), 1.0, 1 / math.Sqrt(3)}
	for kind, name := range []string{"sine", "square", "triangle"} {
		fmt.Printf("RMS of a %s of peak 1: %.6f from 1000 samples, exactly %.6f\n", name, rms(kind, 1000), exact[kind])
	}
}
