// Every two-input gate's truth table, Boolean identities checked on every input,
// and NOT, AND, OR and XOR built from NAND gates alone.
package main

import "fmt"

func nand(a, b int) int { return 1 - (a & b) }

func main() {
	fmt.Println("A B  AND OR XOR NAND NOR XNOR")
	for a := 0; a <= 1; a++ {
		for b := 0; b <= 1; b++ {
			fmt.Printf("%d %d   %d   %d   %d    %d    %d    %d\n", a, b, a&b, a|b, a^b, nand(a, b), 1-(a|b), 1-(a^b))
		}
	}
	identities := []struct {
		name string
		rule func(a, b, c int) bool
	}{
		{"A + 0 = A", func(a, b, c int) bool { return (a | 0) == a }},
		{"A . 1 = A", func(a, b, c int) bool { return (a & 1) == a }},
		{"A + not A = 1", func(a, b, c int) bool { return (a | (1 - a)) == 1 }},
		{"A . not A = 0", func(a, b, c int) bool { return (a & (1 - a)) == 0 }},
		{"A + A = A", func(a, b, c int) bool { return (a | a) == a }},
		{"A + A B = A", func(a, b, c int) bool { return (a | (a & b)) == a }},
		{"A + not A B = A + B", func(a, b, c int) bool { return (a | ((1 - a) & b)) == (a | b) }},
		{"A (B + C) = A B + A C", func(a, b, c int) bool { return (a & (b | c)) == ((a & b) | (a & c)) }},
		{"not (A B) = not A + not B", func(a, b, c int) bool { return 1-(a&b) == ((1 - a) | (1 - b)) }},
		{"not (A + B) = not A . not B", func(a, b, c int) bool { return 1-(a|b) == ((1 - a) & (1 - b)) }},
	}
	for _, id := range identities {
		holds := 0
		for k := 0; k < 8; k++ {
			if id.rule(k>>2&1, k>>1&1, k&1) {
				holds++
			}
		}
		fmt.Printf("holds for %d of 8 inputs: %s\n", holds, id.name)
	}
	// NAND alone: NOT is a NAND with its inputs joined; the rest follow.
	matches := [4]int{}
	count := func(k int, ok bool) {
		if ok {
			matches[k]++
		}
	}
	for k := 0; k < 4; k++ {
		a, b := k>>1&1, k&1
		t := nand(a, b)
		count(0, nand(a, a) == 1-a)
		count(1, nand(t, t) == a&b)
		count(2, nand(nand(a, a), nand(b, b)) == a|b)
		count(3, nand(nand(a, t), nand(b, t)) == a^b)
	}
	for k, name := range []string{"NOT from 1 NAND", "AND from 2 NANDs", "OR from 3 NANDs", "XOR from 4 NANDs"} {
		fmt.Printf("%s: right on %d of 4 inputs\n", name, matches[k])
	}
}
