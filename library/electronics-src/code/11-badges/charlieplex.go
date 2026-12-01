// Charlieplexing: n pins drive n (n - 1) LEDs, one between every ordered pair of pins. Each
// step drives one pin high and one low and leaves the rest floating; the scan lights each LED
// for 1/N of the time, so it needs N times the current to look as bright.
package main

import "fmt"

func main() {
	n, step, names := 3, 0, "ABC"
	for high := 0; high < n; high++ {
		for low := 0; low < n; low++ {
			if high == low {
				continue
			}
			pins := make([]byte, n)
			for pin := range pins {
				switch pin {
				case high:
					pins[pin] = '1'
				case low:
					pins[pin] = '0'
				default:
					pins[pin] = 'z'
				}
			}
			fmt.Printf("step %d: A B C = %c %c %c, lighting the LED from %c to %c\n", step, pins[0], pins[1], pins[2],
				names[high], names[low])
			step++
		}
	}
	fmt.Println("pins  LEDs   each lit  peak current for 1 mA average")
	for _, n := range []int{2, 3, 4, 5, 6, 8, 10} {
		leds := n * (n - 1)
		extra := ""
		if leds > 20 {
			extra = ", more than a pin can give"
		}
		fmt.Printf("%4d  %4d  %7.2f%%  %3d mA%s\n", n, leds, 100/float64(leds), leds, extra)
	}
	supplies, drops := []float64{3.3, 5.0, 5.0}, []float64{1.8, 1.8, 3.0}
	colours := []string{"red", "red", "blue"}
	for k := range supplies {
		words := "two LEDs in series glow faintly"
		if supplies[k] < 2*drops[k] {
			words = "the floating pins' paths stay dark"
		}
		fmt.Printf("%.1f V with %-4s LEDs at %.1f V: two in series need %.1f V, so %s\n", supplies[k], colours[k],
			drops[k], 2*drops[k], words)
	}
}
