// Aliasing: where frequencies above half the sampling rate land, and samples that cannot
// tell two sines apart.
package main

import (
	"fmt"
	"math"
)

// tidy shows a rounding remainder such as -5e-16, where the answer is zero, as zero.
func tidy(x float64) float64 {
	if math.Abs(x) < 1e-9 {
		return 0
	}
	return x
}

// alias is |f - k f_s| for the nearest whole k: the frequency the samples show.
func alias(f, fs float64) float64 {
	k := math.Floor(f/fs + 0.5)
	return math.Abs(f - k*fs)
}

func main() {
	pi, fs := math.Pi, 10e3
	for _, f := range []float64{1e3, 4e3, 6e3, 9e3, 11e3, 21e3, 49e3} {
		fmt.Printf("%2.0f kHz sampled at %.0f kHz looks like %.0f kHz\n", f/1e3, fs/1e3, alias(f, fs)/1e3)
	}
	for n := 0; n < 6; n++ {
		a := math.Sin(2 * pi * 1e3 * float64(n) / fs)
		b := math.Sin(2 * pi * 11e3 * float64(n) / fs)
		fmt.Printf("sample %d: 1 kHz gives %7.4f, 11 kHz gives %7.4f\n", n, tidy(a), tidy(b))
	}
	audio := 20e3
	fmt.Printf("to keep audio up to 20 kHz, sample faster than %.0f kHz; CDs use 44.1 kHz\n", 2*audio/1e3)
}
