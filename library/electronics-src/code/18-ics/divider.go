// Dividing a clock by N with a 50 % duty cycle. A counter runs 0 to N - 1 on rising edges, and a flip-flop a
// is high while the counter is below (N + 1) / 2. For even N that is half the cycles and a is the output. For
// odd N, a is high half a clock too long, so a second flip-flop b copies a on falling edges and the output is
// a AND b, which trims the extra half clock. The model steps through rising and falling edges in turn, as the
// Verilog module oddiv does in hardware.
package main

import "fmt"

const steps = 30

func run(divide int) ([]int, []int) {
	count, a, b := 0, 1, 0
	clk, out := make([]int, steps), make([]int, steps)
	for h := 0; h < steps; h++ {
		if h%2 == 0 {
			if count == divide-1 {
				count = 0
			} else {
				count++
			}
			a = 0
			if count < (divide+1)/2 {
				a = 1
			}
		} else {
			b = a
		}
		clk[h] = 1 - h%2
		if divide%2 == 1 {
			out[h] = a & b
		} else {
			out[h] = a
		}
	}
	return clk, out
}

func show(bits []int) string {
	s := ""
	for _, v := range bits {
		if v == 1 {
			s += "#"
		} else {
			s += "."
		}
	}
	return s
}

func main() {
	clk, _ := run(2)
	fmt.Println("clock      " + show(clk))
	for _, divide := range []int{2, 3, 5} {
		_, out := run(divide)
		high := 0
		for _, v := range out[steps-2*divide:] {
			high += v
		}
		fmt.Printf("divide %d   %s  high %d of %d half clocks, the last period\n", divide, show(out), high, 2*divide)
	}
}
