// Phase control. A triac across the mains, fired some time after each zero crossing, conducts for
// the rest of that half cycle and stops when its current falls through zero. Fired at the angle a (0 at
// the crossing, pi at the end of the half cycle), a resistive load gets the fraction
// 1 - a / pi + sin(2 a) / (2 pi) of the full power, and the square root of that of the full rms voltage.
// The delay after a crossing is a / (2 pi f). The hardware counts clocks from each zero-crossing pulse
// and gives the triac's gate a short pulse when the count reaches the delay it is set to.
package main

import (
	"fmt"
	"math"
)

func fraction(a float64) float64 {
	return 1 - a/math.Pi + math.Sin(2*a)/(2*math.Pi)
}

func main() {
	pi := math.Pi
	volts, hz, watts := 230.0, 50.0, 1000.0
	fmt.Println("a 1000 W heater on 230 V, 50 Hz:")
	fmt.Println("  angle     delay     power    rms")
	for degrees := 0; degrees <= 150; degrees += 30 {
		a := float64(degrees) * pi / 180
		share := fraction(a)
		fmt.Printf("  %4d %7.2f ms %7.1f W %6.1f V\n", degrees, a/(2*pi*hz)*1000, watts*share, volts*math.Sqrt(share))
	}
	fmt.Println("the angle for a given power, found by halving the interval:")
	for _, want := range []float64{0.25, 0.5, 0.75} {
		lo, hi := 0.0, pi
		for n := 0; n < 60; n++ {
			mid := (lo + hi) / 2
			if fraction(mid) > want {
				lo = mid
			} else {
				hi = mid
			}
		}
		fmt.Printf("  %3.0f %%: %5.1f degrees, %4.2f ms after the crossing\n", want*100, lo*180/pi, lo/(2*pi*hz)*1000)
	}
	const half, width, idle = 100, 3, 255
	delays := []int{20, 50, 80}
	count, gate, last := idle, 0, 0
	fmt.Printf("a firing counter at 10 kHz, %d clocks to each half cycle, the delay changed each half cycle:\n", half)
	for clock := 0; clock < 3*half; clock++ {
		zc := clock%half == 0
		delay := delays[clock/half]
		gate = 0
		if delay <= count && count < delay+width {
			gate = 1
		}
		if zc {
			count = 0
		} else if count != idle {
			count++
		}
		if gate == 1 && last == 0 {
			start := clock % half
			a := float64(start) / half * pi
			fmt.Printf("  delay %2d: gate pulse %2d clocks after the crossing, %5.1f degrees, %4.1f %% power\n", delay,
				start, float64(start)/half*180, fraction(a)*100)
		}
		last = gate
	}
}
