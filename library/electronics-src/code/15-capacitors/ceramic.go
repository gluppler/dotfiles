// Class 2 ceramic capacitors. The EIA code gives the temperature range and how far the value may
// move across it: X7R is -55 to 125 C within 15 %. They also age, losing a fixed share per decade of
// hours since they were last heated past their Curie point, C(t) = C(1 h) (1 - k log10 t); and they
// lose value under DC bias, read here from a curve like the ones datasheets print.
package main

import (
	"fmt"
	"math"
)

var curve = [][2]float64{{0.0, 100.0}, {1.0, 92.0}, {2.0, 78.0}, {3.0, 62.0}, {4.0, 49.0}, {5.0, 39.0}, {6.3, 30.0}}

// Percent of the 0 V value left at v volts, between the points of the curve.
func bias(v float64) float64 {
	for i := 0; i+1 < len(curve); i++ {
		if v <= curve[i+1][0] {
			step := (curve[i+1][1] - curve[i][1]) * (v - curve[i][0]) / (curve[i+1][0] - curve[i][0])
			return curve[i][1] + step
		}
	}
	return curve[len(curve)-1][1]
}

var low = map[byte]int{'X': -55, 'Y': -30, 'Z': 10}
var high = map[byte]int{'4': 65, '5': 85, '6': 105, '7': 125, '8': 150, '9': 200}
var change = map[byte]string{'P': "+/-10%", 'R': "+/-15%", 'S': "+/-22%", 'T': "+22/-33%", 'U': "+22/-56%", 'V': "+22/-82%"}

func main() {
	for _, code := range []string{"X7R", "X5R", "X6S", "X8R", "Y5V", "Z5U"} {
		fmt.Printf("%s: %d C to %d C, the value within %s of its 25 C value\n", code, low[code[0]], high[code[1]],
			change[code[2]])
	}
	codes := []string{"X7R", "X5R", "Y5V"}
	ks := []float64{1.5, 2.5, 6.0}
	for i, code := range codes {
		fmt.Printf("%s ageing %.1f%% a decade: 1000 h %.1f%%, 10 years %.1f%%\n", code, ks[i], -ks[i]*math.Log10(1000.0),
			-ks[i]*math.Log10(87660.0))
	}
	fmt.Println("a 10 uF 6.3 V X5R 0603 under DC bias:")
	for _, volts := range []float64{1.8, 3.3, 5.0} {
		fmt.Printf("  at %.1f V: %.1f%% left, %.2f uF\n", volts, bias(volts), 10*bias(volts)/100)
	}
	worst := 10 * 0.9 * bias(3.3) / 100 * (1 - 2.5*3/100) * 0.85
	fmt.Printf("at 3.3 V after 1000 h, at 85 C, and 10%% low from the factory: %.2f uF of the 10 marked\n", worst)
}
