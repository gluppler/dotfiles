// A key matrix: keys and pins for each shape, the fewest pins for a number of keys, and the
// scan of the figure's matrix with keys 0,0, 0,1 and 1,0 pressed, with a diode at each key and
// without. A low level spreads from the driven row through pressed keys; without diodes it can
// also spread back out of a row, and a key that is not pressed reads as pressed.
package main

import "fmt"

var pressed = [][2]int{{0, 0}, {0, 1}, {1, 0}}

// columnsLow has bit c set if column c reads low while row is driven low.
func columnsLow(row int, diodes bool) int {
	rows, cols, changed := 1<<row, 0, true // the nets pulled low
	for changed {
		changed = false
		for _, key := range pressed {
			r, c := key[0], key[1]
			if rows>>r&1 == 1 && cols>>c&1 == 0 { // from the column through the key into the row
				cols |= 1 << c
				changed = true
			}
			if !diodes && cols>>c&1 == 1 && rows>>r&1 == 0 { // back out into another row
				rows |= 1 << r
				changed = true
			}
		}
	}
	return cols
}

func isPressed(r, c int) bool {
	for _, key := range pressed {
		if key[0] == r && key[1] == c {
			return true
		}
	}
	return false
}

func main() {
	for _, s := range [][2]int{{3, 3}, {4, 4}, {5, 12}, {8, 8}} {
		fmt.Printf("%d x %2d: %3d keys on %2d pins\n", s[0], s[1], s[0]*s[1], s[0]+s[1])
	}
	for _, keys := range []int{16, 60, 104} {
		best, rows, cols := 0, 0, 0
		for r := 1; r <= keys; r++ {
			c := (keys + r - 1) / r
			if best == 0 || r+c < best {
				best, rows, cols = r+c, r, c
			}
		}
		fmt.Printf("%3d keys need at least %d pins, as %d rows of %d\n", keys, best, rows, cols)
	}
	for _, diodes := range []bool{true, false} {
		if diodes {
			fmt.Println("with a diode at each key:")
		} else {
			fmt.Println("without diodes:")
		}
		for row := 0; row < 3; row++ {
			cols := columnsLow(row, diodes)
			reads, keys := "", ""
			for c := 0; c < 3; c++ {
				if cols>>c&1 == 1 {
					reads += "0"
					keys += fmt.Sprintf(" %d,%d", row, c)
					if !isPressed(row, c) {
						keys += " (a ghost)"
					}
				} else {
					reads += "1"
				}
			}
			if keys == "" {
				keys = " none"
			}
			fmt.Printf("  row %d low: columns read %s, keys%s\n", row, reads, keys)
		}
	}
}
