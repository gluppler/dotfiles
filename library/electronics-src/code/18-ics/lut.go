// A lookup table is a tiny memory: a 4-input LUT holds 16 bits, and the inputs a3 a2 a1 a0 choose one of them,
// so it makes any function of four inputs. The 16 bits, its INIT value, are the function's truth table, bit i
// being the output for input i. A wider function needs a tree of LUTs: an n-input AND needs
// ceil((n - 1) / 3) of them, since each LUT4 merges four signals into one. The Verilog module lut4 is the
// hardware: a 16-to-1 multiplexer reading the INIT bits.
package main

import "fmt"

func fn(k, a int) int {
	switch k {
	case 0:
		if a == 15 {
			return 1
		}
		return 0
	case 1:
		return (a ^ a>>1 ^ a>>2 ^ a>>3) & 1
	case 2:
		if a&1+a>>1&1+a>>2&1 >= 2 {
			return 1
		}
		return 0
	default:
		if a>>2&1 == 1 {
			return a >> 1 & 1
		}
		return a & 1
	}
}

func main() {
	names := []string{"AND4", "XOR4", "MAJ3", "MUX2"}
	inits := make([]int, 4)
	for k, name := range names {
		init := 0
		for a := 0; a < 16; a++ {
			init |= fn(k, a) << a
		}
		inits[k] = init
		fmt.Printf("%s: INIT 16'h%04x\n", name, init)
	}
	fmt.Println("a3a2a1a0  AND4 XOR4 MAJ3 MUX2")
	for a := 0; a < 16; a++ {
		row := fmt.Sprintf("  %d%d%d%d   ", a>>3&1, a>>2&1, a>>1&1, a&1)
		for _, init := range inits {
			row += fmt.Sprintf("%5d", init>>a&1)
		}
		fmt.Println(row)
	}
	for _, n := range []int{4, 8, 16, 32, 64} {
		fmt.Printf("LUT4s for an AND of %d inputs: %d\n", n, (n-1+2)/3)
	}
}
