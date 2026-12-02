// Power, derating and the voltage limit for thick-film chip resistors. Full power is allowed up to
// 70 C around the part, falling in a straight line to nothing at 155 C. Above the critical
// resistance V^2 / P the working-voltage limit is reached before the power limit. Then five loads at
// 85 C, each given the smallest size that runs it at no more than half its derated power.
package main

import "fmt"

var names = []string{"0402", "0603", "0805", "1206", "2512"}
var rated = []float64{0.0625, 0.1, 0.125, 0.25, 1.0}
var vmax = []int{50, 75, 150, 200, 200}
var knee, zero = 70.0, 155.0 // C: full power up to knee, none at zero

// The fraction of rated power allowed at ambient temperature t.
func derate(t float64) float64 {
	if t <= knee {
		return 1.0
	}
	if t >= zero {
		return 0.0
	}
	return (zero - t) / (zero - knee)
}

func main() {
	fmt.Println("size  rated W  max V  critical R   allowed W at 85 C, 125 C")
	for i := range names {
		v := float64(vmax[i])
		fmt.Printf("%s  %7.4f  %5d  %6.2f kohm   %7.4f, %7.4f\n", names[i], rated[i], vmax[i], v*v/rated[i]/1e3,
			rated[i]*derate(85), rated[i]*derate(125))
	}
	ambient := 85.0
	volts := []float64{3.3, 5.0, 12.0, 24.0, 100.0, 400.0}
	ohms := []float64{10e3, 330.0, 1e3, 2.2e3, 220e3, 10e6}
	for k := range volts {
		watts := volts[k] * volts[k] / ohms[k]
		choice := -1
		for i := 0; i < len(names) && choice < 0; i++ {
			if watts <= 0.5*rated[i]*derate(ambient) && volts[k] <= float64(vmax[i]) {
				choice = i
				fmt.Printf("%5.1f V across %10.1f ohm: %.4f W -> %s, allowed %.4f W and %d V\n", volts[k], ohms[k], watts,
					names[i], rated[i]*derate(ambient), vmax[i])
			}
		}
		if choice < 0 {
			fmt.Printf("%5.1f V across %10.1f ohm: %.4f W, but %.0f V is over every size's limit: use several in series "+
				"or a high-voltage part\n", volts[k], ohms[k], watts, volts[k])
		}
	}
}
