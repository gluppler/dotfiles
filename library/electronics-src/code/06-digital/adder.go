// Four-bit two's complement: a ripple-carry adder built from full adders, negation by
// inverting and adding 1, overflow, and how far each carry ripples.
package main

import "fmt"

// fullAdder gives S = A xor B xor C_in and C_out = A B + C_in (A xor B).
func fullAdder(a, b, cin int) (s, cout int) {
	return a ^ b ^ cin, (a & b) | (cin & (a ^ b))
}

// ripple adds two 4-bit numbers one bit at a time, returning the sum and every bit's carry out.
func ripple(x, y int) (total, carries int) {
	carry := 0
	for i := 0; i < 4; i++ {
		var s int
		s, carry = fullAdder(x>>i&1, y>>i&1, carry)
		total |= s << i
		carries |= carry << i
	}
	return
}

// signed counts the top bit as -8.
func signed(x int) int {
	if x&8 != 0 {
		return x - 16
	}
	return x
}

// longestRun is the most bits in a row that pass a carry on: the adder's delay, in carry delays.
func longestRun(carries int) int {
	best, run := 0, 0
	for i := 0; i < 4; i++ {
		run++
		if carries>>i&1 == 0 {
			run = 0
		}
		if run > best {
			best = run
		}
	}
	return best
}

func main() {
	for _, x := range []int{0, 1, 5, 7, 8, 15} {
		neg, _ := ripple(^x&15, 1) // invert every bit, then add 1 with the same adder
		fmt.Printf("%04b: unsigned %2d, signed %2d; negated %04b = %2d\n", x, x, signed(x), neg, signed(neg))
	}
	for _, p := range [][2]int{{3, 4}, {5, 3}, {15, 1}, {9, 12}, {6, 10}, {7, 9}} {
		x, y := p[0], p[1]
		s, carries := ripple(x, y)
		overflow := (carries >> 2 & 1) ^ (carries >> 3 & 1) // carry into the top bit differs from carry out
		fmt.Printf("%04b + %04b = %04b: unsigned %2d + %2d = %2d carry %d, signed %2d + %2d = %2d overflow %d, carry chain %d\n",
			x, y, s, x, y, s, carries>>3&1, signed(x), signed(y), signed(s), overflow, longestRun(carries))
	}
	for n := 4; n <= 64; n *= 2 {
		fmt.Printf("%2d-bit ripple adder at 200 ps per carry: %5d ps at worst\n", n, n*200)
	}
}
