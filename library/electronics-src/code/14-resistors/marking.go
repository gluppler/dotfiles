// Reading resistor markings: colour bands, four or five of them with the last for tolerance; the
// three- and four-digit codes on chip resistors, with R standing for the decimal point; and the
// EIA-96 code, two digits for an E96 value and a letter for the multiplier.
package main

import (
	"fmt"
	"math"
	"strings"
)

var colours = []string{"black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "grey", "white"}
var tolNames = []string{"brown", "red", "green", "blue", "violet", "grey", "gold", "silver"}
var tolValues = []float64{1.0, 2.0, 0.5, 0.25, 0.1, 0.05, 5.0, 10.0}
var letters = "ZYRXSABHCDEF"
var letterExp = []int{-3, -2, -2, -1, -1, 0, 1, 1, 2, 3, 4, 5}

// n times 10 to the e, multiplying or dividing by an exact power of ten.
func scaled(n float64, e int) float64 {
	p := 1.0
	for i := 0; i < e || i < -e; i++ {
		p = p * 10
	}
	if e >= 0 {
		return n * p
	}
	return n / p
}

// A resistance in ohm, kohm, Mohm or mohm to three significant figures.
func show(v float64) string {
	if v == 0 {
		return "0 ohm"
	}
	x, unit := v*1e3, "mohm"
	if v >= 1e6 {
		x, unit = v/1e6, "Mohm"
	} else if v >= 1e3 {
		x, unit = v/1e3, "kohm"
	} else if v >= 1 {
		x, unit = v, "ohm"
	}
	if x >= 100 {
		return fmt.Sprintf("%.0f %s", x, unit)
	}
	if x >= 10 {
		return fmt.Sprintf("%.1f %s", x, unit)
	}
	return fmt.Sprintf("%.2f %s", x, unit)
}

// A tolerance with no trailing zeros: 5, 0.5 or 0.25.
func percent(t float64) string {
	if t == math.Floor(t) {
		return fmt.Sprintf("%.0f", t)
	}
	if t*10 == math.Floor(t*10) {
		return fmt.Sprintf("%.1f", t)
	}
	return fmt.Sprintf("%.2f", t)
}

func index(list []string, name string) int {
	for i, s := range list {
		if s == name {
			return i
		}
	}
	return -1
}

func main() {
	sets := [][]string{{"brown", "black", "orange", "gold"}, {"red", "red", "gold", "gold"},
		{"blue", "grey", "red", "silver"}, {"orange", "orange", "black", "brown", "brown"},
		{"green", "blue", "black", "black", "brown"}}
	for _, bands := range sets {
		n := 0
		for _, name := range bands[:len(bands)-2] {
			n = n*10 + index(colours, name)
		}
		m := bands[len(bands)-2]
		e := index(colours, m)
		if e < 0 {
			e = -2
			if m == "gold" {
				e = -1
			}
		}
		v := scaled(float64(n), e)
		t := tolValues[index(tolNames, bands[len(bands)-1])]
		fmt.Printf("%s: %s +/-%s%%, so %s to %s\n", strings.Join(bands, " "), show(v), percent(t), show(v*(1-t/100)),
			show(v*(1+t/100)))
	}
	for _, code := range []string{"103", "472", "1002", "2490", "4R7", "R010", "000", "01C", "68X", "44D"} {
		last := code[len(code)-1]
		if point := strings.Index(code[:len(code)-1], "R"); point >= 0 {
			n := 0
			for _, ch := range strings.Replace(code, "R", "", 1) {
				n = n*10 + int(ch-'0')
			}
			fmt.Printf("%s: R marks the point: %s\n", code, show(scaled(float64(n), -(len(code)-1-point))))
		} else if last >= 'A' && last <= 'Z' {
			index := int(code[0]-'0')*10 + int(code[1]-'0')
			e := letterExp[strings.IndexByte(letters, last)]
			value := int(math.Floor(100*math.Pow(10, float64(index-1)/96) + 0.5))
			factor := fmt.Sprintf("x%.0f", scaled(1, e))
			if e < 0 {
				factor = fmt.Sprintf("x%.*f", -e, scaled(1, e))
			}
			fmt.Printf("%s: EIA-96, %s is %d and %c is %s: %s\n", code, code[:2], value, last, factor,
				show(scaled(float64(value), e)))
		} else {
			n, e := 0, int(last-'0')
			for _, ch := range code[:len(code)-1] {
				n = n*10 + int(ch-'0')
			}
			v := scaled(float64(n), e)
			if v == 0 {
				fmt.Printf("%s: zero ohms, a jumper\n", code)
			} else {
				words := "four"
				if len(code) == 3 {
					words = "three"
				}
				fmt.Printf("%s: %s digits, %d then %d zeros: %s\n", code, words, n, e, show(v))
			}
		}
	}
}
