// Servo pulses from a timer; stepper step angle and speed; the half-step coil sequence,
// forwards and in full steps backwards; and microstepping currents.
package main

import (
	"fmt"
	"math"
	"strings"
)

var half = [8]int{0b1000, 0b1100, 0b0100, 0b0110, 0b0010, 0b0011, 0b0001, 0b1001} // coils A B /A /B

// tidy shows a rounding remainder such as -1e-16, where the answer is zero, as zero.
func tidy(x float64) float64 {
	if math.Abs(x) < 1e-9 {
		return 0
	}
	return x
}

func main() {
	pi := math.Pi
	fmt.Println("servo: a 1 MHz timer counting to 20000 gives the 20 ms period")
	for width := 1000; width <= 2000; width += 250 { // microseconds
		fmt.Printf("  compare %d: a %.3f ms pulse, about %5.1f degrees\n", width, float64(width)/1000,
			float64(width-1500)*90/1000)
	}
	steps := 200
	fmt.Printf("stepper: %d steps a revolution, %.1f degrees a step\n", steps, 360/float64(steps))
	for _, run := range [][2]int{{200, 1}, {1000, 1}, {1000, 16}, {6400, 16}} {
		fmt.Printf("  %4d steps/s, m = %2d microsteps: %6.2f rpm\n", run[0], run[1],
			60*float64(run[0])/float64(steps*run[1]))
	}
	for k, coils := range half {
		words := "one coil"
		if k%2 == 1 {
			words = "two coils"
		}
		fmt.Printf("half step %d: A B /A /B = %04b, %s\n", k, coils, words)
	}
	phase, words := 1, []string{}
	for k := 0; k < 4; k++ {
		phase = (phase + 6) % 8 // back two half steps: full steps skip the one-coil states
		words = append(words, fmt.Sprintf("%04b", half[phase]))
	}
	fmt.Printf("full steps backwards from 1100: %s\n", strings.Join(words, " "))
	for k := 0; k <= 8; k++ { // eighth steps from one full step to the next: 0 to 90 electrical degrees
		angle := float64(k) * 90 / 8
		ia, ib := math.Cos(angle*pi/180), math.Sin(angle*pi/180) // at 1 A
		fmt.Printf("  microstep %d: theta_e %5.2f, I_A %.4f A, I_B %.4f A, |I| %.4f A\n", k, angle, tidy(ia), ib,
			math.Sqrt(ia*ia+ib*ib))
	}
}
