// E-series values: n values per decade, each about 10^(1/n) times the last, rounded to two
// significant figures for E3 to E24 and three for E48 to E192. The rule against the old E24 list,
// whether a series with its tolerance covers every value, and the nearest values to some targets.
package main

import (
	"fmt"
	"math"
)

var E24 = []int{10, 11, 12, 13, 15, 16, 18, 20, 22, 24, 27, 30, 33, 36, 39, 43, 47, 51, 56, 62, 68, 75, 82, 91}

// The k-th value of series En by the rule: 10..99 for n <= 24, 100..999 above.
func rule(n, k int) int {
	scale := 100.0
	if n <= 24 {
		scale = 10
	}
	return int(math.Floor(scale*math.Pow(10, float64(k)/float64(n)) + 0.5))
}

// Value k of En as used (E24 from its list); k = n is the first value of the next decade.
func mantissa(n, k int) int {
	if k == n {
		if n <= 24 {
			return 100
		}
		return 1000
	}
	if n == 24 {
		return E24[k]
	}
	return rule(n, k)
}

// 10 to the integer power e, as a double, by repeated multiplying.
func power(e int) float64 {
	p := 1.0
	for i := 0; i < e; i++ {
		p = p * 10
	}
	return p
}

func main() {
	fmt.Println("E96 by the rule, 100 to 976:")
	for row := 0; row < 8; row++ {
		for j := 0; j < 12; j++ {
			end := " "
			if j == 11 {
				end = "\n"
			}
			fmt.Printf("%4d%s", rule(96, 12*row+j), end)
		}
	}
	fmt.Println("E24: the rule against the list in use:")
	for k := 0; k < 24; k++ {
		if rule(24, k) != E24[k] {
			fmt.Printf("  step %2d: rule %d, in use %d\n", k, rule(24, k), E24[k])
		}
	}
	fmt.Print("E12 is every second E24 value:")
	for k := 0; k < 24; k += 2 {
		fmt.Printf(" %d", E24[k])
	}
	fmt.Print("\nE6 is every fourth:")
	for k := 0; k < 24; k += 4 {
		fmt.Printf(" %d", E24[k])
	}
	fmt.Print(" and E3 every eighth:")
	for k := 0; k < 24; k += 8 {
		fmt.Printf(" %d", E24[k])
	}
	fmt.Println()
	ns := []int{6, 12, 24, 48, 96, 192}
	tols := []float64{20, 10, 5, 2, 1, 0.5}
	for i, n := range ns {
		step := math.Pow(10, 1/float64(n))
		span := (1 + tols[i]/100) / (1 - tols[i]/100)
		verdict := "gaps between the bands"
		if span >= step {
			verdict = "the tolerance bands overlap, every value is covered"
		}
		fmt.Printf("E%-3d at %4.1f%%: step x%.4f, band spans x%.4f: %s\n", n, tols[i], step, span, verdict)
	}
	for _, target := range []float64{4900.0, 1234.0, 7000.0, 62.0} {
		d := int(math.Floor(math.Log10(target)))
		for pass := 0; pass < 2; pass++ {
			n, digits := 24, 2
			if pass == 1 {
				n, digits = 96, 3
			}
			best, err := 0.0, 1e9
			for k := 0; k <= n; k++ {
				e := d - (digits - 1)
				var value float64
				if e >= 0 {
					value = float64(mantissa(n, k)) * power(e)
				} else {
					value = float64(mantissa(n, k)) / power(-e)
				}
				gap := math.Abs(math.Log(target / value))
				if gap < err {
					best, err = value, gap
				}
			}
			if n == 24 {
				fmt.Printf("wanted %.1f ohm: nearest E24 %.1f (%.2f%%)", target, best, (best-target)/target*100)
			} else {
				fmt.Printf(", nearest E96 %.1f (%.2f%%)\n", best, (best-target)/target*100)
			}
		}
	}
}
