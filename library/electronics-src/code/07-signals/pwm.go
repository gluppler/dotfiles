// PWM from a timer: the counter top for a frequency, the compare value for a duty cycle,
// the average it delivers, and the RC filter that smooths it into a voltage.
package main

import (
	"fmt"
	"math"
)

func main() {
	pi := math.Pi
	fClk, fPwm, supply := 16e6, 20e3, 3.3
	top := int(fClk/fPwm) - 1 // the counter runs from 0 to top, then starts again
	fmt.Printf("%.0f MHz clock, %.0f kHz PWM: count 0 to %d, %d counts a period\n", fClk/1e6, fPwm/1e3, top, top+1)
	for _, duty := range []float64{0.10, 0.25, 0.50, 0.90} {
		compare := int(duty*float64(top+1) + 0.5)
		high := 0
		for count := 0; count <= top; count++ { // one period: the pin is high while count < compare
			if count < compare {
				high++
			}
		}
		fmt.Printf("  D = %2.0f%%: compare %3d, high for %3d of %d counts, average %.3f V\n", duty*100, compare, high,
			top+1, supply*float64(high)/float64(top+1))
	}
	fmt.Printf("an 8-bit timer with a prescaler of 64: %.1f Hz\n", fClk/(64*256))
	r, c := 10e3, 1e-6
	for _, f := range []float64{1e3, 20e3} {
		// Ripple of the filtered 50% PWM, valid while RC is much longer than a period.
		fmt.Printf("RC filter 10k and 1 uF, cutoff %.1f Hz: at %2.0f kHz the ripple is about %7.3f mV\n",
			1/(2*pi*r*c), f/1e3, supply*0.25/(f*r*c)*1e3)
	}
}
