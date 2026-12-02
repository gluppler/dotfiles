// Schmitt trigger thresholds, and a noisy signal through a plain comparator and a Schmitt trigger.
package main

import (
	"fmt"
	"strconv"
	"strings"
)

func main() {
	r1, r2, vsat := 10e3, 100e3, 12.0
	vt := r1 / r2 * vsat
	fmt.Printf("R1 10k, R2 100k, output +-%.0f V: thresholds +-%.2f V, hysteresis %.2f V\n", vsat, vt, 2*vt)

	seed := uint64(1)
	plain, plainSwitches := -vsat, 0
	schmitt, when := -vsat, []string{}
	for k := 0; k < 800; k++ {
		// Two periods of a triangle from -2 V to +2 V ...
		phase := k % 400
		v := 6.0 - float64(phase)*0.02
		if phase < 200 {
			v = -2.0 + float64(phase)*0.02
		}
		// ... plus repeatable noise of up to 0.5 V each way, from a linear congruential generator.
		seed = (seed*1103515245 + 12345) % 2147483648
		v += (float64(seed)/2147483648.0 - 0.5) * 1.0
		level := -vsat
		if v > 0 {
			level = vsat
		}
		if level != plain {
			plain, plainSwitches = level, plainSwitches+1
		}
		if (schmitt < 0 && v > vt) || (schmitt > 0 && v < -vt) {
			schmitt = -schmitt
			when = append(when, strconv.Itoa(k))
		}
	}
	fmt.Printf("plain comparator: %d switches\n", plainSwitches)
	fmt.Printf("Schmitt trigger: %d switches, at samples %s\n", len(when), strings.Join(when, ", "))
}
