// Debouncing the button in the figure: the contact sampled every millisecond, and a new level
// accepted only after five equal readings in a row.
package main

import "fmt"

// bounce is the contact in tenths of a millisecond: (when it changed, the new level). 1 is released.
var bounce = [][2]int{{0, 1}, {50, 0}, {54, 1}, {59, 0}, {61, 1}, {68, 0}, {70, 1}, {73, 0},
	{250, 1}, {253, 0}, {258, 1}, {260, 0}, {264, 1}}

func contact(ms int) int {
	level := 1
	for _, b := range bounce {
		if b[0] <= ms*10 {
			level = b[1]
		}
	}
	return level
}

func main() {
	state, count := 1, 0
	var raw, clean []byte
	var changes []int
	for ms := 0; ms <= 40; ms++ {
		sample := contact(ms)
		if sample == state {
			count = 0
		} else {
			count++
			if count >= 5 { // five readings in a row that differ from the output: accept the new level
				state, count = sample, 0
				changes = append(changes, ms)
			}
		}
		raw = append(raw, byte('0'+sample))
		clean = append(clean, byte('0'+state))
	}
	fmt.Println("ms         0         10        20        30        40")
	fmt.Println("raw        " + string(raw))
	fmt.Println("debounced  " + string(clean))
	fmt.Printf("pressed: the output falls at %d ms, %d ms after the first bounce at 5 ms\n", changes[0], changes[0]-5)
	fmt.Printf("released: the output rises at %d ms, %d ms after the contact opens at 25 ms\n", changes[1], changes[1]-25)
	rawChanges, cleanChanges := 0, 0
	for k := 1; k <= 40; k++ {
		if raw[k] != raw[k-1] {
			rawChanges++
		}
		if clean[k] != clean[k-1] {
			cleanChanges++
		}
	}
	fmt.Printf("level changes: %d in the raw samples, %d after debouncing\n", rawChanges, cleanChanges)
}
