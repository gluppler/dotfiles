// Reading a capacitor's markings. Three characters give the value in picofarads: two figures and a
// power of ten, so 104 is 10 x 10^4 pF, 100 nF, and 100 is only 10 pF; a 9 as the power means x 0.1,
// and R stands for the decimal point, as in 4R7. A letter after gives the tolerance, and a digit and a
// letter the rated voltage, as 1H for 50 V. Values are worked in tenths of a picofarad, as whole
// numbers, the way a decoder in hardware would hold them.
package main

import (
	"fmt"
	"strconv"
	"strings"
)

// The value in tenths of a picofarad, or -1 if the code makes no sense.
func tenths(code string) int64 {
	a, b, c := int64(code[0])-'0', int64(code[1])-'0', int64(code[2])-'0'
	if code[1] == 'R' {
		return a*10 + c
	}
	if a < 0 || a > 9 || b < 0 || b > 9 || c < 0 || c > 9 || c == 8 {
		return -1
	}
	if c == 9 {
		return a*10 + b
	}
	value := (a*10 + b) * 10
	for i := int64(0); i < c; i++ {
		value *= 10
	}
	return value
}

func show(value int64, unit string, scale int64) string {
	whole, part := value/scale, value%scale
	text := strconv.FormatInt(whole, 10)
	if part != 0 {
		text += "."
		for part != 0 {
			scale /= 10
			text += strconv.FormatInt(part/scale, 10)
			part %= scale
		}
	}
	return text + " " + unit
}

func name(value int64) string {
	if value < 10000 {
		return show(value, "pF", 10)
	}
	if value < 10000000 {
		return show(value, "nF", 10000)
	}
	return show(value, "uF", 10000000)
}

var tolerance = [][2]string{{"B", "+/-0.1 pF"}, {"C", "+/-0.25 pF"}, {"D", "+/-0.5 pF"}, {"F", "+/-1%"}, {"G", "+/-2%"},
	{"J", "+/-5%"}, {"K", "+/-10%"}, {"M", "+/-20%"}, {"Z", "+80/-20%"}}
var volts = [][2]string{{"0G", "4"}, {"0J", "6.3"}, {"1A", "10"}, {"1C", "16"}, {"1E", "25"}, {"1V", "35"}, {"1H", "50"},
	{"2A", "100"}, {"2E", "250"}, {"2W", "450"}, {"2J", "630"}}

func lookup(table [][2]string, key string) string {
	for _, row := range table {
		if row[0] == key {
			return row[1]
		}
	}
	return "?"
}

func main() {
	for _, code := range []string{"4R7", "109", "100", "101", "471", "222", "103", "473", "104", "224", "105", "226", "108"} {
		value := tenths(code)
		if value >= 0 {
			fmt.Printf("%s: %s\n", code, name(value))
		} else {
			fmt.Printf("%s: not a value code\n", code)
		}
	}
	var parts []string
	for _, row := range tolerance {
		parts = append(parts, row[0]+" "+row[1])
	}
	fmt.Println("tolerance letters: " + strings.Join(parts, ", "))
	parts = nil
	for _, row := range volts {
		parts = append(parts, row[0]+" "+row[1]+" V")
	}
	fmt.Println("voltage codes: " + strings.Join(parts, ", "))
	for _, mark := range []string{"104K1H", "475M1A", "220J2A"} {
		fmt.Printf("%s: %s, %s, %s V\n", mark, name(tenths(mark[:3])), lookup(tolerance, mark[3:4]), lookup(volts, mark[4:]))
	}
}
