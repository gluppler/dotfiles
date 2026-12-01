// Clock error. A clock whose crystal is off by e parts per million gains or loses e microseconds every second:
// 20 ppm is 1.7 seconds a day and ten minutes a year. A 32.768 kHz tuning-fork crystal runs fastest at its
// turnover temperature, about 25 C, and slower on either side along a parabola, 0.034 ppm per degree squared. A
// real-time clock can be trimmed digitally: in a window of 64 seconds, 2^21 cycles, a calibration value n makes
// n of the seconds one cycle shorter, speeding the clock by n / 2^21, about 0.477 ppm a step. The Verilog module
// is that divider; its testbench runs a copy scaled down to 16 cycles a second and 8-second windows.
package main

import (
	"fmt"
	"strconv"
	"strings"
)

func main() {
	fmt.Println("  error ppm   s per day   s per 30 days   min per year")
	for _, ppm := range []int{1, 5, 10, 20, 50, 100} {
		day := float64(ppm) * 0.0864
		fmt.Printf("%11d%12.3f%16.2f%15.2f\n", ppm, day, day*30, day*365/60)
	}
	fmt.Println("a 32.768 kHz tuning fork, turnover 25 C, 0.034 ppm per C squared")
	fmt.Println("  temperature C   slow by ppm   s per day")
	for _, t := range []int{-20, -10, 0, 10, 25, 40, 60, 85} {
		slow := 0.034 * float64(t-25) * float64(t-25)
		fmt.Printf("%15d%14.2f%12.2f\n", t, slow, slow*0.0864)
	}
	step := 1e6 / 2097152.0
	fmt.Printf("digital trim, n of every 64 seconds one cycle short: %.4f ppm a step\n", step)
	fmt.Println("  slow by ppm    n   left ppm")
	for _, slow := range []float64{3.0, 8.3, 21.25, 29.0} {
		n := int(slow/step + 0.5)
		fmt.Printf("%13.2f%5d%11.3f\n", slow, n, slow-float64(n)*step)
	}
	div, win, trim := 16, 8, 3
	count, sec, cycles := 0, 0, 0
	var lengths []string
	total := 0
	for i := 0; i < 2*div*win; i++ {
		cycles++
		last := div - 1
		if sec < trim {
			last = div - 2
		}
		if count == last {
			count = 0
			if sec == win-1 {
				sec = 0
			} else {
				sec++
			}
			if len(lengths) < win {
				total += cycles
			}
			lengths = append(lengths, strconv.Itoa(cycles))
			cycles = 0
		} else {
			count++
		}
	}
	fmt.Printf("scaled down: %d cycles a second, %d-second windows, trim %d\n", div, win, trim)
	fmt.Println("  second lengths: " + strings.Join(lengths, " "))
	fmt.Printf("  cycles per window: %d instead of %d\n", total, div*win)
}
