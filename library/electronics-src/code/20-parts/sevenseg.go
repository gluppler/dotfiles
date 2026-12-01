// A multiplexed seven-segment display. Segments a to g of every digit are wired in parallel and each digit has
// its own common pin; the driver lights one digit at a time, fast enough that the eye sees them all. Each digit is
// lit for 1/N of the time, so for the same apparent brightness its segments need N times the average current, the
// resistor is set for that peak, and a digit's common pin carries up to eight segments' peak at once. The Verilog
// modules are the hardware: a decoder from four bits to segments, and a scanner that steps through four digits.
package main

import "fmt"

var seg = []int{0x3F, 0x06, 0x5B, 0x4F, 0x66, 0x6D, 0x7D, 0x07, 0x7F, 0x6F, 0x77, 0x7C, 0x39, 0x5E, 0x79, 0x71}

func mark(s, bit int, c string) string {
	if s&bit != 0 {
		return c
	}
	return " "
}

func main() {
	fmt.Println("  value   gfedcba   segments lit")
	for v := 0; v < 16; v++ {
		s := seg[v]
		bits := ""
		for k := 6; k >= 0; k-- {
			if s>>k&1 == 1 {
				bits += "1"
			} else {
				bits += "0"
			}
		}
		lit := ""
		for k := 0; k < 7; k++ {
			if s>>k&1 == 1 {
				lit += string("abcdefg"[k])
			}
		}
		fmt.Printf("%7X%10s   %s\n", v, bits, lit)
	}
	value := 0x2026
	rows := []string{"  ", "  ", "  "}
	for d := 0; d < 4; d++ {
		s := seg[value>>(12-4*d)&15]
		rows[0] += " " + mark(s, 1, "_") + "  "
		rows[1] += mark(s, 32, "|") + mark(s, 64, "_") + mark(s, 2, "|") + " "
		rows[2] += mark(s, 16, "|") + mark(s, 8, "_") + mark(s, 4, "|") + " "
	}
	fmt.Printf("the scanner showing %04X:\n", value)
	for _, row := range rows {
		fmt.Println(row)
	}
	fmt.Println("scanned at 100 Hz, 1.5 mA average a segment, 5 V, red LEDs of 2.0 V, 0.5 V lost in the drivers")
	fmt.Println("  digits   on-time ms   peak mA   resistor ohm   common pin mA")
	for _, n := range []int{1, 2, 4, 8} {
		peak := 1.5 * float64(n)
		fmt.Printf("%8d%13.2f%10.1f%15.0f%16.0f\n", n, 10.0/float64(n), peak, 2.5/(peak/1000), 8*peak)
	}
}
