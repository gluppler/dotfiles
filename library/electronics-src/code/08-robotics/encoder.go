// A quadrature decoder: the lookup table generated from the state sequence, a shaft turning
// forwards then backwards with one missed edge, and speed from the count.
package main

import (
	"fmt"
	"math"
	"strings"
)

// sequence is A and B turning forwards: A leads B by a quarter cycle.
var sequence = [4][2]int{{0, 0}, {1, 0}, {1, 1}, {0, 1}}

func main() {
	// Previous AB in bits 3 and 2, new AB in bits 1 and 0: +1 forwards, -1 backwards, 0 otherwise.
	var step [16]int
	for k := 0; k < 4; k++ {
		a, b := sequence[k][0], sequence[k][1]
		na, nb := sequence[(k+1)%4][0], sequence[(k+1)%4][1]
		step[a<<3|b<<2|na<<1|nb] = 1
		step[na<<3|nb<<2|a<<1|b] = -1
	}
	listed := []string{}
	for _, v := range step {
		listed = append(listed, fmt.Sprint(v))
	}
	fmt.Printf("step[16] = {%s}\n", strings.Join(listed, ", "))
	// Ten edges forwards, six back, a jump of two places (an edge missed), and two more forwards.
	moves := []int{}
	for k := 0; k < 19; k++ {
		switch {
		case k < 10:
			moves = append(moves, 1)
		case k < 16:
			moves = append(moves, -1)
		case k == 16:
			moves = append(moves, 2)
		default:
			moves = append(moves, 1)
		}
	}
	place, count, errors, last := 0, 0, 0, 0
	for _, m := range moves {
		place = (place + m + 4) % 4
		now := sequence[place][0]<<1 | sequence[place][1]
		count += step[last<<2|now]
		missed := last^now == 3 // both lines changed at once: the table cannot say which way
		words := ""
		if missed {
			errors++
			words = ", an edge missed"
		}
		fmt.Printf("%02b -> %02b: step %2d, count %2d%s\n", last, now, step[last<<2|now], count, words)
		last = now
	}
	fmt.Printf("errors: %d\n", errors)
	pi, counts, dt := math.Pi, 1440.0, 0.01 // counts a revolution (360 lines, four edges each), the sampling period
	fmt.Printf("96 counts in 10 ms: omega = 2 pi dn / (N dt) = %.3f rad/s, %.0f rpm\n", 2*pi*96/(counts*dt),
		96/(counts*dt)*60)
	fmt.Printf("slowly, 3 counts in 10 ms reads %.3f rad/s; timing 3.2 ms between edges reads %.3f rad/s\n",
		2*pi*3/(counts*dt), 2*pi/(counts*0.0032))
}
