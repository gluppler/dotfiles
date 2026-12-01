// Smoothing noisy readings: an 8-sample moving average and an exponential moving average
// with alpha = 1/8, both in integers as firmware does them.
package main

import (
	"fmt"
	"math"
)

func main() {
	seed := uint64(1)
	ring, total := [8]int{1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000}, 8000 // settled at the resting level, 1000
	avg8 := 8 * 1000                                                              // eight times the exponential average
	errors := [3]int{}
	fmt.Println(" n   raw  mean8   ema8")
	for n := 0; n < 48; n++ {
		seed = (seed*1103515245 + 12345) % 2147483648
		base := 2000
		if n < 16 {
			base = 1000
		}
		x := base + int((seed>>16)%129) - 64 // a step, plus noise of up to 64 each way
		total += x - ring[n%8]                // a running sum: add the newest, drop the oldest
		ring[n%8] = x
		mean := total >> 3
		avg8 += x - avg8>>3 // y += (x - y) / 8, kept scaled up by 8 so no step is lost
		ema := avg8 >> 3
		if n%4 == 3 {
			fmt.Printf("%2d  %4d   %4d   %4d\n", n, x, mean, ema)
		}
		if n >= 32 {
			for k, v := range []int{x, mean, ema} {
				errors[k] += (v - 2000) * (v - 2000)
			}
		}
	}
	rms := func(e int) float64 { return math.Sqrt(float64(e) / 16) }
	fmt.Printf("RMS error over the last 16 readings: raw %.1f, moving average %.1f, exponential %.1f\n",
		rms(errors[0]), rms(errors[1]), rms(errors[2]))
	pi, dt := math.Pi, 1e-3
	fmt.Printf("alpha = dt / (RC + dt) = 1/8 is RC = 7 dt: at 1 kHz sampling, %.0f ms, a cutoff of %.1f Hz\n",
		7*dt*1e3, 1/(2*pi*7*dt))
}
