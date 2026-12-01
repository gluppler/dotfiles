// A binary counter as a frequency divider, timed the way a logic analyser would,
// and a shift register taking in a byte one bit per clock.
package main

import "fmt"

func main() {
	period := 62.5 // ns: a 16 MHz clock
	count := 0
	var first, second [8]float64
	for bit := range first {
		first[bit], second[bit] = -1, -1
	}
	for k := 1; k <= 512; k++ { // clock edges at k * period
		last := count
		count = (count + 1) % 256
		for bit := 0; bit < 8; bit++ {
			if last>>bit&1 == 0 && count>>bit&1 == 1 { // this output rose
				if first[bit] < 0 {
					first[bit] = float64(k) * period
				} else if second[bit] < 0 {
					second[bit] = float64(k) * period
				}
			}
		}
	}
	fClk := 16e6
	for bit := 0; bit < 8; bit++ {
		fmt.Printf("Q%d: measured %8.3f kHz, f_clk / 2^%d = %8.3f kHz\n", bit, 1e6/(second[bit]-first[bit]), bit+1,
			fClk/float64(int(1)<<(bit+1))/1e3)
	}
	shift, b := 0, 0b10110010
	for k := 0; k < 8; k++ {
		in := b >> (7 - k) & 1 // most significant bit first
		shift = (shift<<1 | in) & 255
		fmt.Printf("clock %d: in %d, outputs %08b\n", k+1, in, shift)
	}
}
