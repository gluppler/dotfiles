// A 2:1 multiplexer from gates, a 4:1 multiplexer from three of them, and a 2-to-4 decoder.
package main

import "fmt"

// mux2 is Y = not S . D0 + S . D1.
func mux2(s, d0, d1 int) int { return ((1 - s) & d0) | (s & d1) }

// mux4 uses two 2:1 multiplexers to pick within each pair and a third to pick the pair.
func mux4(s1, s0, d int) int {
	low := mux2(s0, d&1, d>>1&1)
	high := mux2(s0, d>>2&1, d>>3&1)
	return mux2(s1, low, high)
}

// decoder sets exactly one output high: Y3 Y2 Y1 Y0 as a 4-bit number.
func decoder(a1, a0 int) int {
	return (a1&a0)<<3 | (a1&(1-a0))<<2 | ((1-a1)&a0)<<1 | ((1 - a1) & (1 - a0))
}

func main() {
	fmt.Println("S D0 D1  Y")
	for k := 0; k < 8; k++ {
		s, d0, d1 := k>>2&1, k>>1&1, k&1
		fmt.Printf("%d  %d  %d  %d\n", s, d0, d1, mux2(s, d0, d1))
	}
	d := 0b1011
	for sel := 0; sel < 4; sel++ {
		fmt.Printf("4:1 with D3..D0 = %04b, select %02b: Y = %d\n", d, sel, mux4(sel>>1, sel&1, d))
	}
	for a := 0; a < 4; a++ {
		fmt.Printf("decoder input %02b: Y3..Y0 = %04b\n", a, decoder(a>>1, a&1))
	}
}
