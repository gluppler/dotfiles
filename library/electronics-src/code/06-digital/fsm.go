// A traffic light as a state machine, run from a 32-bit millisecond clock that wraps round.
package main

import (
	"fmt"
	"math"
)

const (
	green = iota
	yellow
	red
)

var (
	names = []string{"GREEN", "YELLOW", "RED"}
	next  = []int{yellow, red, green}
	hold  = []uint32{30000, 4000, 30000} // milliseconds in each state
)

func main() {
	start := uint32(math.MaxUint32 - 9999) // the clock wraps to 0 ten seconds in
	state, since := green, start
	fmt.Printf("clock starts at %d, ten seconds before it wraps\n", start)
	for t := uint32(1); t <= 140000; t++ {
		ms := start + t // wraps, as a hardware counter does
		// Unsigned subtraction: the elapsed time stays right across the wrap.
		if ms-since >= hold[state] {
			state, since = next[state], ms
			fmt.Printf("after %6d ms (clock %10d): %s\n", t, ms, names[state])
		}
	}
}
