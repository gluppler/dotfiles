// ADC steps and codes, and the quantisation noise of an ideal converter measured on a sine.
package main

import (
	"fmt"
	"math"
)

func main() {
	pi, vref := math.Pi, 3.3
	for _, bits := range []int{8, 10, 12, 16} {
		lsb := vref / float64(int(1)<<bits)
		fmt.Printf("%2d bits: %5d steps, LSB %8.4f mV, ideal SNR %5.1f dB\n", bits, 1<<bits, lsb*1e3,
			6.02*float64(bits)+1.76)
	}
	lsb := vref / 4096
	for _, vin := range []float64{0.0, 1.0, 1.65, 3.2995} {
		code := int(math.Floor(vin/lsb + 0.5))
		fmt.Printf("12 bits, %.4f V in: code %4d, reading back %.4f V\n", vin, code, float64(code)*lsb)
	}
	for _, bits := range []int{4, 8, 12} {
		// Quantise a full-scale sine, then compare the error's power with the signal's.
		top := float64(int(1)<<bits - 1)
		signal, noise := 0.0, 0.0
		for n := 0; n < 10000; n++ {
			x := (math.Sin(2*pi*0.0123456789*float64(n)) + 1) / 2 * top
			e := math.Floor(x+0.5) - x
			centred := x - top/2
			signal += centred * centred
			noise += e * e
		}
		fmt.Printf("%2d bits on a sine: measured SNR %5.1f dB, 6.02 N + 1.76 = %5.1f dB\n", bits,
			10*math.Log10(signal/noise), 6.02*float64(bits)+1.76)
	}
}
