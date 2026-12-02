// Charge, current, voltage, power and energy, and how long a battery lasts.
package main

import "fmt"

// electron is the charge on one electron, in coulombs.
var electron = 1.602176634e-19

// energyWh is E = Q V, with the charge in ampere-hours.
func energyWh(capacityMah, volts float64) float64 { return capacityMah / 1000 * volts }

// runtimeH is t = Q / I_avg.
func runtimeH(capacityMah, currentMa float64) float64 { return capacityMah / currentMa }

func main() {
	amps := 0.001
	fmt.Printf("1 mA is %.3f x 10^15 electrons a second\n", amps/electron/1e15)
	coulombs, volts := 2.0, 5.0
	fmt.Printf("%.0f C lifted through %.0f V gains %.0f J\n", coulombs, volts, coulombs*volts)
	watts := volts * 0.2
	fmt.Printf("5 V at 200 mA is %.2f W; for an hour that is %.0f J, or %.2f Wh\n", watts, watts*3600, watts)
	cells := []struct {
		mah   int
		volts float64
		loads []int
	}{{2000, 3.7, []int{200, 50, 10}}, {220, 3.0, []int{10, 2, 1}}}
	for _, c := range cells {
		fmt.Printf("%d mAh at %.1f V holds %.2f Wh\n", c.mah, c.volts, energyWh(float64(c.mah), c.volts))
		for _, ma := range c.loads {
			fmt.Printf("  at %d mA it lasts about %.1f h\n", ma, runtimeH(float64(c.mah), float64(ma)))
		}
	}
}
