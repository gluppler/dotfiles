// Addressable LEDs: the 24 bits of one colour, green first, as the pulses on the data line;
// then frame time, refresh rate and current for strings of different lengths, and the
// brightness a supply allows.
package main

import "fmt"

func main() {
	red, green, blue := 255, 128, 0 // orange
	grb := green<<16 | red<<8 | blue
	bits := ""
	for k := 23; k >= 0; k-- {
		bits += fmt.Sprint(grb >> k & 1)
	}
	fmt.Printf("orange, red %d, green %d, blue %d, sent green first: %s %s %s\n", red, green, blue, bits[0:8], bits[8:16],
		bits[16:24])
	period := 1.25 // us a bit
	for k := 0; k < 2; k++ {
		high := 0.40 // us: a long pulse is a 1, a short one a 0
		if bits[k] == '1' {
			high = 0.80
		}
		fmt.Printf("bit %d is a %c: high %.2f us, low %.2f us\n", k, bits[k], high, period-high)
	}
	fmt.Printf("each bit takes 1.25 us, so one LED's colour takes %.2f us\n", 24*period)
	fmt.Println("  LEDs  frame (us)  frames/s  white  at 25%")
	perLED := 0.06 // A at full white
	for _, leds := range []int{8, 60, 144, 300} {
		frame := 30*leds + 50 // with the 50 us reset at the end
		amps := float64(leds) * perLED
		fmt.Printf("%6d  %10.1f  %8.0f  %5.2f A  %5.2f A\n", leds, float64(frame), 1e6/float64(frame), amps, amps/4)
	}
	supply, sixty, logic, five := 2.0, 60.0, 3.3, 5.0
	fmt.Printf("a 2 A supply runs 60 LEDs at no more than %.1f%% brightness on white\n", supply/(sixty*perLED)*100)
	fmt.Printf("a 5 V LED needs %.1f V for a 1 on its data input: 3.3 V logic is %.1f V short\n", 0.7*five, 0.7*five-logic)
}
